"""Offline checks for bounded GitHub release previews and serial publication."""

import importlib.util
import io
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.error import HTTPError

spec = importlib.util.spec_from_file_location(
    "releases", Path(__file__).with_name("paper-releases.py")
)
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)


def failure(status, headers):
    return HTTPError(
        "https://api.github.com/", status, "error", headers, io.BytesIO(b"{}")
    )


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name)
        repo_root = patch.object(r, "root", self.root)
        repo_root.start()
        self.addCleanup(repo_root.stop)
        for name in ("a", "b"):
            (self.root / name / ".git").mkdir(parents=True)
        r.headers = {}
        r.gate = r.RequestGate()

    def test_pause_shared_across_workers(self):
        with (
            patch.object(r.time, "monotonic", side_effect=[10, 10, 10, 13, 13, 13.25]),
            patch.object(r.gate.cancel, "wait") as wait,
        ):
            r.gate.wait()
            r.gate.pause(3)
            r.gate.wait()
            r.gate.wait()
            self.assertEqual([c.args[0] for c in wait.call_args_list], [3, 0.25])

    def test_limited_reads_retry(self):
        result = io.BytesIO(b'{"ok":true}')
        result.headers = {}
        with (
            patch.object(
                r, "api_open", side_effect=[failure(429, {"Retry-After": "7"}), result]
            ),
            patch.object(r, "gate") as g,
        ):
            self.assertEqual(r.api("example"), {"ok": True})
            g.pause.assert_called_once_with(7)
            self.assertEqual(g.wait.call_count, 2)

    def test_reset_and_backoff(self):
        with patch.object(r.time, "time", return_value=100):
            self.assertEqual(
                r.cooldown(
                    {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "175"}, 0
                ),
                76,
            )
        self.assertEqual([r.cooldown({}, i) for i in range(3)], [60, 120, 240])

    def test_no_retry_on_write_or_permission_failure(self):
        for body, err in [
            ({}, failure(429, {})),
            ({}, TimeoutError()),
            (None, failure(403, {})),
        ]:
            with (
                patch.object(r, "api_open", side_effect=err) as send,
                self.assertRaises(SystemExit),
            ):
                r.api("example/releases", body)
            send.assert_called_once()
            r.gate = r.RequestGate()

    def test_parallel_preview_and_serial_recheck(self):
        barrier = threading.Barrier(2, timeout=3)
        main = threading.current_thread()
        ready = ("ready", ("v0.1.0", "v0.2.0", "abc", 1))

        def plan(name):
            if threading.current_thread() != main:
                barrier.wait()
            return ready

        def publish(path, body):
            self.assertIs(threading.current_thread(), main)
            self.assertEqual(body["body"], "v0.2.0")
            return dict(body, html_url=path, id=123)

        with (
            patch.multiple(
                r,
                select=Mock(return_value=["b", "a"]),
                guard=Mock(),
                auth=Mock(return_value={}),
                plan=Mock(side_effect=plan),
                api=Mock(side_effect=publish),
            ),
            patch.object(r.sys, "argv", ["release", "--apply", "--jobs", "2"]),
            patch.object(r.time, "sleep") as sleep,
        ):
            r.run()
            self.assertEqual(r.plan.call_count, 4)
            self.assertEqual(
                [c.args[0] for c in r.api.call_args_list], ["a/releases", "b/releases"]
            )
            sleep.assert_called_with(2)

    def test_cached_release_skips_network_and_auth(self):
        snapshot = self.root / "a/.git/push-all-remote-tags"
        snapshot.write_text("obj refs/tags/v1.10.0\nold refs/tags/v1.9.0\n")
        r.remember("a", "v1.10.0", "abc", {"v1.10.0": 123})
        with (
            patch.object(r, "select", return_value=["a"]),
            patch.object(r, "git", side_effect=[snapshot.read_text().strip(), "abc"]),
            patch.object(r, "auth") as auth,
            patch.object(r, "api") as api,
            patch.object(r.sys, "argv", ["release", "--apply"]),
        ):
            r.run()
            auth.assert_not_called()
            api.assert_not_called()

    def test_stale_moved_missing_or_corrupt_cache_is_a_miss(self):
        snapshot = self.root / "a/.git/push-all-remote-tags"
        tag = "obj refs/tags/v1.0.0"
        r.remember("a", "v1.0.0", "abc", {"v1.0.0": 123})
        self.assertIsNone(r.cached_current("a"))
        snapshot.write_text(tag)
        with patch.object(r, "git", return_value=tag + "\nnew refs/tags/v2.0.0"):
            self.assertIsNone(r.cached_current("a"))
        with patch.object(r, "git", side_effect=[tag, "changed"]):
            self.assertIsNone(r.cached_current("a"))
        with patch.object(r, "CACHE_SECONDS", 0):
            self.assertIsNone(r.cached_current("a"))
        snapshot.with_name("paper-releases.json").write_text("{")
        self.assertIsNone(r.cached_current("a"))

    def test_forced_refresh_and_publish_recheck(self):
        with (
            patch.object(r, "select", return_value=["a"]),
            patch.object(r, "cached_current") as cached,
            patch.object(
                r,
                "plan",
                side_effect=[("ready", ("v1", "v2", "abc", 1)), ("current", "v2")],
            ),
            patch.object(r, "auth", return_value={}),
            patch.object(r, "guard"),
            patch.object(r, "api") as api,
            patch.object(r.sys, "argv", ["release", "--refresh", "--apply"]),
            self.assertRaisesRegex(SystemExit, "changed during preview"),
        ):
            r.run()
        cached.assert_not_called()
        api.assert_not_called()
