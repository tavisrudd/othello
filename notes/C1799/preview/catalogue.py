"""Build the public subject and paper views from the portfolio reading guides."""
import re
from html import escape

import markdown


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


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
<label for="paper-query" class="eyebrow">Search by title or subject</label>
<input type="search" id="paper-query" autocomplete="off"
 style="display:block;width:100%;font:inherit;color:inherit;background:transparent;
 border:1px solid currentColor;padding:.6em;margin:.5em 0">
<p id="paper-count" role="status"></p>
<script>
document.addEventListener("DOMContentLoaded", () => {
  const input = document.querySelector("#paper-query");
  const groups = [...document.querySelectorAll(".paper-group")];
  function search() {
    const terms = input.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const group of groups) {
      const subject = group.querySelector("h2").textContent.toLowerCase();
      let found = 0;
      for (const link of group.querySelectorAll(".row")) {
        const text = subject + " " + link.textContent.toLowerCase();
        const match = terms.every(term => text.includes(term));
        link.style.display = match ? "" : "none";
        if (match) found++;
      }
      group.style.display = found ? "" : "none";
      count += found;
    }
    document.querySelector("#paper-count").textContent =
      count === 0 ? "No matches. Try a shorter search." : count + (count === 1 ? " paper" : " papers");
  }
  input.addEventListener("input", search);
  window.addEventListener("pageshow", search);
  search();
});
</script>
"""


def generate(root, out, page):
    """Return (subject, URL, paper count) tuples in the source reading order."""
    source = (root / "ABSTRACTS.md").read_text(encoding="utf-8")
    sections = re.split(r"^## (.+)$", source, flags=re.M)
    subjects = []
    catalogue = ['<h1>Investigate</h1>', SEARCH]
    paths = set()
    for subject, section in zip(sections[1::2], sections[2::2]):
        group = "subject/" + slug(subject)
        entries = re.split(r"^#{3,4} (.+)$", section, flags=re.M)
        rows = []
        back = f'<a href="{group}/">{escape(subject)}</a>'
        for title, text in zip(entries[1::2], entries[2::2]):
            title = title.replace("*(companion)*", "(companion)")
            path = "paper/" + slug(title)
            if path in paths or text.count("> **Abstract.**") != 1:
                raise ValueError(f"Check catalogue entry {title}")
            paths.add(path)
            rows.append(f'<a class="row" href="{path}/">{escape(title)}</a>')
            body = reading(text.strip().removesuffix("---").rstrip())
            page(path, title, f'<article class="reading"><p class="eyebrow">{back}</p>'
                 f'<h1>{escape(title)}</h1>{body}<p>More in {back}</p></article>')
        listing = '<div class="listing">' + "".join(rows) + '</div>'
        subjects.append((subject, group + "/", len(rows)))
        page(group, subject, '<a class="eyebrow" href="explore/">All subjects</a>'
             f'<h1>{escape(subject)}</h1>{listing}')
        catalogue.append(f'<section class="paper-group"><h2>{back}</h2>{listing}</section>')
    if not paths or len(paths) != source.count("> **Abstract.**"):
        raise ValueError("Check catalogue coverage")
    page("investigate", "Investigate", "".join(catalogue))
    return subjects
