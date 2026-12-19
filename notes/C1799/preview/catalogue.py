"""Build the public subject and paper views from the portfolio reading guides."""
from pathlib import Path
import re
import sys
from html import escape

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'papers/scripts'))
import paper_routes


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def mark_readers(site):
    """Use the Readers built in this release, including newly added papers."""
    index = site/'papers/index.html'
    readers = {p.parent.parent.relative_to(site).as_posix() + '/'
               for p in paper_routes.pages(site/'paper', '*/read/index.html')}

    marked = set()

    def mark(match):
        path, title = match.groups()
        if path not in readers:
            return match[0]
        marked.add(path)
        return (f'<div class="reader-entry">{match[0]}'
                f'<a class="reader-sigil" href="{path}read/" title="Open Interactive Reader" '
                f'aria-label="Open Interactive Reader for {title}">'
                '<svg aria-hidden="true" viewBox="0 0 20 18" fill="none" stroke="currentColor" '
                'stroke-linejoin="round" stroke-width="1.5">'
                '<path d="M10 4Q6 1 1.5 2.5v12Q6 13 10 16q4-3 8.5-1.5v-12Q14 1 10 4v12"/>'
                '</svg></a></div>')

    html = re.sub(r'<a class="row" href="(paper/[^"]+/)"[^>]*>([^<]*)</a>', mark, index.read_text())
    if readers != marked:
        raise ValueError(f'Readers missing from Papers list: {sorted(readers - marked)}')
    index.write_text(html)


def reading(text):
    # Keep both sorts of TeX delimiters out of Markdown's emphasis and escape rules.
    formulas = []

    def protect(match):
        formulas.append(escape(match[1] or match[2]))
        return f"MATHPLACEHOLDER{len(formulas)}END"

    text = re.sub(r"\$(.+?)\$|\\\((.+?)\\\)", protect, text)
    # Keep the concept DOI as a readable link, without third-party badge images.
    text = re.sub(r"\[!\[([^\]]*DOI)\]\([^)]+\)\]\(https://doi.org/([^)]+)\)",
                  r"[\1 \2](https://doi.org/\2)", text)
    body = markdown.markdown(text)
    return re.sub(r"MATHPLACEHOLDER(\d+)END", lambda m: r"\(" + formulas[int(m[1])-1] + r"\)", body)


SEARCH = r"""
<div class="paper-tools">
<button type="button" id="toggle-fields" hidden>Expand all</button>
<label for="paper-query" class="eyebrow">Search by title or field</label>
<input type="search" id="paper-query" autocomplete="off">
<span id="paper-count" role="status"></span>
</div>
<script>
document.addEventListener("DOMContentLoaded", () => {
  const input = document.querySelector("#paper-query");
  const toggle = document.querySelector("#toggle-fields");
  const groups = [...document.querySelectorAll(".paper-group")];
  let previous = null;
  function updateButton() {
    const visible = groups.filter(group => !group.hidden);
    toggle.disabled = !visible.length;
    toggle.textContent = visible.length && visible.every(group => group.open)
      ? "Collapse all" : "Expand all";
  }
  toggle.hidden = false;
  toggle.addEventListener("click", () => {
    cancelHover();
    const expand = groups.some(group => !group.hidden && !group.open);
    for (const group of groups) if (!group.hidden) group.open = expand;
    updateButton();
  });
  const mouseHover = matchMedia("(any-hover: hover) and (any-pointer: fine)");
  let hoverTimer;
  function cancelHover() {
    clearTimeout(hoverTimer);
  }
  for (const group of groups) {
    group.addEventListener("toggle", updateButton);
    const heading = group.querySelector("summary");
    heading.addEventListener("pointerenter", event => {
      cancelHover();
      if (event.pointerType !== "mouse" || !mouseHover.matches || group.open) return;
      hoverTimer = setTimeout(() => {
        if (heading.matches(":hover") && !group.hidden) group.open = true;
      }, 1000);
    });
    heading.addEventListener("pointerleave", cancelHover);
    heading.addEventListener("pointercancel", cancelHover);
    heading.addEventListener("click", cancelHover);
  }
  window.addEventListener("blur", cancelHover);
  function search() {
    cancelHover();
    const terms = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    if (terms.length && !previous) previous = new Set(groups.filter(group => group.open));
    const matched = new Set();  // a paper in a series is listed twice
    for (const group of groups) {
      const subject = group.querySelector("summary span").textContent.toLowerCase();
      let found = 0;
      for (const link of group.querySelectorAll("a.row")) {
        const text = subject + " " + link.textContent.toLowerCase();
        const match = terms.every(term => text.includes(term));
        link.hidden = !match;
        if (match) { found++; matched.add(link.getAttribute("href")); }
      }
      group.hidden = !found;
      group.querySelector("small").textContent = found;
      if (terms.length) group.open = !!found;
      else if (previous) group.open = previous.has(group);
    }
    if (!terms.length) previous = null;
    const series = document.querySelector("#series");
    if (series) series.hidden = groups.every(group => group.hidden || !group.matches(".series"));
    const count = matched.size;
    document.querySelector("#paper-count").textContent =
      count === 0 ? "No matches" : count + (count === 1 ? " paper" : " papers");
    updateButton();
  }
  input.addEventListener("input", search);
  window.addEventListener("pageshow", search);
  search();
});
</script>
"""


def paper_paths(root):
    """Map each catalogue title to its page path."""
    source = (root / "ABSTRACTS.md").read_text(encoding="utf-8")
    return {title: "paper/" + alias
            for alias, (title, _, _) in paper_routes.catalogue(source).items()}


def disciplines(root):
    """Map each page path to the discipline that ABSTRACTS.md assigns to the paper."""
    source = (root / "ABSTRACTS.md").read_text(encoding="utf-8")
    return {"paper/" + alias: subject
            for alias, (_, subject, _) in paper_routes.catalogue(source).items()}


def series(root):
    """Return the series with their (numeral, title, path) lists."""
    papers = paper_routes.catalogue((root / "ABSTRACTS.md").read_text(encoding="utf-8"))
    return [{**entry, "parts": [(paper_routes.numeral(n), papers[alias][0], "paper/" + alias)
                                for n, alias in enumerate(entry["papers"], 1)]}
            for entry in paper_routes.series(papers)]


def generate(root, out, page):
    """Return (subject, URL, paper count) tuples in the source reading order."""
    source = (root / "ABSTRACTS.md").read_text(encoding="utf-8")
    sections = re.split(r"^## (.+)$", source, flags=re.M)
    subjects = []
    catalogue = ["""<div class="eyebrow">Papers</div><h1>Fields of research</h1>
<p><a href="docs/">Open the interactive atlas ↗</a> &nbsp; <a href="atlas/atlas.pdf">Atlas PDF</a></p>""", SEARCH]
    paths = set()
    routes = paper_paths(root)
    for subject, section in zip(sections[1::2], sections[2::2]):
        group = "subject/" + slug(subject)
        entries = re.split(r"^#{3,4} (.+)$", section, flags=re.M)
        rows = []
        back = f'<a href="{group}/">{escape(subject)}</a>'
        for title, text in zip(entries[1::2], entries[2::2]):
            title = title.replace("*(companion)*", "(companion)")
            path = routes[title]
            if path in paths or text.count("> **Abstract.**") != 1:
                raise ValueError(f"Check catalogue entry {title}")
            paths.add(path)
            rows.append(f'<a class="row" href="{path}/">{escape(title)}</a>')
            body = reading(text.strip().removesuffix("---").rstrip())
            page(path, title, f'<article class="reading"><p class="eyebrow">{back}</p>'
                 f'<h1>{escape(title)}</h1>{body}<p>More in {back}</p></article>')
        listing = '<div class="listing">' + "".join(rows) + '</div>'
        subjects.append((subject, group + "/", len(rows)))
        page(group, subject, '<a class="eyebrow" href="papers/">All fields</a>'
             f'<h1>{escape(subject)}</h1>{listing}')
        catalogue.append(f'<details class="paper-group"><summary><span>{escape(subject)}</span>'
                         f'<small>{len(rows)}</small></summary>{listing}</details>')
    if not paths or len(paths) != source.count("> **Abstract.**"):
        raise ValueError("Check catalogue coverage")
    # Series repeat papers already counted under their disciplines.
    catalogue.append('<h2 id="series">Series</h2>')
    for entry in series(root):
        title = escape(entry["title"])
        rows = [f'<a class="row" href="{path}/" data-part="{part}">{escape(name)}</a>'
                for part, name, path in entry["parts"]]
        listing = '<div class="listing">' + "".join(rows) + '</div>'
        page("series/" + entry["slug"], entry["title"],
             f'<a class="eyebrow" href="papers/#series">All series</a><h1>{title}</h1>{listing}')
        catalogue.append(f'<details class="paper-group series"><summary><span>{title}</span>'
                         f'<small>{len(rows)}</small></summary>{listing}</details>')
    page("papers", "Papers", "".join(catalogue))
    return subjects
