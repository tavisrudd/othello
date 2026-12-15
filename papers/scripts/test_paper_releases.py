"""Offline checks for bounded GitHub release previews and serial publication."""

import importlib.util
import io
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
            return dict(body, html_url=path)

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
