"""Build the public subject and paper views from the portfolio reading guides."""
import json
import re
from html import escape
from urllib.parse import quote_plus

import markdown

from records import slug


def row(entry):
    """One paper in a list. Guests name their home field, and Readers get a sigil."""
    paper, title = entry.paper, escape(entry.paper.title)
    part = f' data-part="{entry.numeral}"' if entry.numeral else ''
    html = f'<a class="row" href="{paper.path}/"{part}>{title}</a>'
    if paper.reader:
        html = (f'<div class="reader-entry">{html}'
                f'<a class="reader-sigil" href="{paper.path}/read/" title="Open Interactive Reader" '
                f'aria-label="Open Interactive Reader for {title}">'
                '<svg aria-hidden="true" viewBox="0 0 20 18" fill="none" stroke="currentColor" '
                'stroke-linejoin="round" stroke-width="1.5">'
                '<path d="M10 4Q6 1 1.5 2.5v12Q6 13 10 16q4-3 8.5-1.5v-12Q14 1 10 4v12"/>'
                '</svg></a></div>')
    if entry.guest:
        html = f'<div class="guest">{html}<p>Home field: {field_link(paper.home)}</p></div>'
    return html


def field_link(title):
    return f'<a href="subject/{slug(title)}/">{escape(title)}</a>'


def keyword_list(paper):
    """Each keyword opens the Papers page with that search filled in."""
    links = "; ".join(f'<a href="papers/?q={quote_plus(word)}">{escape(word)}</a>' for word in paper.keywords)
    return f'<p class="keywords">Keywords: {links}</p>' if links else ""


def search_data(papers):
    """The keywords and codes of every paper, for the search box."""
    data = {paper.path + "/": [*paper.keywords, *("MSC " + code for code in paper.codes)] for paper in papers}
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f'<script type="application/json" id="paper-keywords">{text}</script>'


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
    # An underscore inside a word or formula, such as F_q, is not emphasis.
    text = re.sub(r"(?<=[^\s(\[*_])_(?=[^\s.,;:)*_])", "\ue000", text)
    body = markdown.markdown(text).replace("\ue000", "_")
    return re.sub(r"MATHPLACEHOLDER(\d+)END", lambda m: r"\(" + formulas[int(m[1])-1] + r"\)", body)


SEARCH = r"""
<div class="paper-tools">
<button type="button" id="toggle-fields" hidden>Expand all</button>
<label for="paper-query" class="eyebrow">Search by title, field or keyword</label>
<input type="search" id="paper-query" autocomplete="off">
<span id="paper-count" role="status"></span>
</div>
<script>
document.addEventListener("DOMContentLoaded", () => {
  const input = document.querySelector("#paper-query");
  const toggle = document.querySelector("#toggle-fields");
  const groups = [...document.querySelectorAll(".paper-group")];
  // check_lists.py repeats these matching rules.
  const fold = text => text.normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
    .replace(/[\u2010-\u2015]/g, "-").toLowerCase();
  const words = text => " " + fold(text).replace(/[^a-z0-9]+/g, " ").trim();
  const keywords = JSON.parse(document.querySelector("#paper-keywords").textContent);
  for (const path in keywords) keywords[path] = keywords[path].map(text => ({text, words: words(text)}));
  // Keywords match from the start of a word, in the singular or plural.
  const has = (keyword, term) => {
    const start = words(term);
    return start !== " " && keyword.words.includes(start.length > 4 ? start.replace(/s$/, "") : start);
  };
  function byKeyword(path, terms) {
    const whole = keywords[path].find(keyword => terms.every(term => has(keyword, term)));
    return whole ? [whole] : terms.map(term => keywords[path].find(keyword => has(keyword, term)));
  }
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
    const terms = fold(input.value).trim().split(/\s+/).filter(Boolean);
    if (terms.length && !previous) previous = new Set(groups.filter(group => group.open));
    const matched = new Set();  // series and guest entries repeat papers
    for (const group of groups) {
      const subject = group.querySelector("summary span").textContent;
      let found = 0;
      for (const link of group.querySelectorAll("a.row")) {
        const text = fold(subject + " " + link.textContent);
        const missing = terms.filter(term => !text.includes(term));
        const hits = missing.length ? byKeyword(link.getAttribute("href"), missing) : [];
        const match = hits.every(Boolean);
        if (match && hits.length) link.dataset.match = [...new Set(hits.map(hit => hit.text))].join("; ");
        else delete link.dataset.match;
        link.hidden = !match;
        link.closest(".guest")?.toggleAttribute("hidden", !match);
        if (match) { found++; matched.add(link.getAttribute("href")); }
      }
      group.hidden = group.parentElement.hidden = !found;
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
    const url = new URL(location), query = input.value.trim();
    if (query) url.searchParams.set("q", query);
    else url.searchParams.delete("q");
    if (url.href !== location.href) history.replaceState(history.state, "", url);
  }
  input.value = new URL(location).searchParams.get("q") ?? input.value;
  input.addEventListener("input", search);
  window.addEventListener("pageshow", search);
  search();
});
</script>
"""


def group_row(group, entries, listing):
    """A collapsible list beside a link to its own page, which must not toggle it."""
    title = escape(group.title)
    kind, label = (' series', 'Series page') if group.kind == 'series' else ('', 'Field page')
    return (f'<div class="group-row"><details class="paper-group{kind}"><summary><span>{title}</span>'
            f'<small>{len(entries)}</small></summary>{listing}</details>'
            f'<a class="group-page" href="{group.path}/" aria-label="{label}: {title}">{label} →</a></div>')


def generate(root, papers, page):
    """Build the paper, subject and series pages from the records."""
    source = (root / "ABSTRACTS.md").read_text(encoding="utf-8")
    entries = re.split(r"^#{3,4} (.+)$", re.sub(r"^## .+$", "", source, flags=re.M), flags=re.M)
    texts = {title.replace("*(companion)*", "(companion)"): text
             for title, text in zip(entries[1::2], entries[2::2])}
    if texts.keys() != papers.by_title.keys() or any(t.count("> **Abstract.**") != 1 for t in texts.values()):
        raise ValueError("Check catalogue coverage")
    for paper in papers.papers:
        home = field_link(paper.home)
        others = (f'<p class="also-in">Also in {" and ".join(map(field_link, paper.guest_in))}</p>'
                  if paper.guest_in else "")
        body = reading(texts[paper.title].strip().removesuffix("---").rstrip())
        page(paper.path, paper.title,
             f'<article class="reading"><p class="eyebrow home-field">{"Home field: " if others else ""}{home}</p>'
             f'{others}<h1>{escape(paper.title)}</h1>{body}{keyword_list(paper)}<p>More in {home}</p></article>')

    sections = {"subject": "", "series": ""}
    for group in papers.fields + papers.series:
        listed = papers.entries(group)
        listing = '<div class="listing">' + "".join(map(row, listed)) + '</div>'
        back, name = ("papers/#series", "All series") if group.kind == "series" else ("papers/", "All fields")
        page(group.path, group.title,
             f'<a class="eyebrow" href="{back}">{name}</a><h1>{escape(group.title)}</h1>{listing}')
        sections[group.kind] += group_row(group, listed, listing)
    page("papers", "Papers", f"""<div class="eyebrow">Papers</div><h1>Fields of research</h1>
<p><a href="docs/">Open the interactive atlas ↗</a> &nbsp;</p>{search_data(papers.papers)}{SEARCH}{sections["subject"]}
<h2 id="series">Series</h2>{sections["series"]}""")
