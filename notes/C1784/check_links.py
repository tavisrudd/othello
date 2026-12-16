"""Check the PDF annotations in the footer of every review page."""
from pathlib import Path
import pymupdf as pdf

channel = {"channel-information-profiles"}
portfolio = [
    {"repair-prices"}, {"compositional-recovery"}, {"skewness-distribution"},
    {"skewness-k3", "skewness-distribution", "skewness-k3-five", "weighted-sphere-moments"},
    {"mds-css-transversal-groups", "ame-lu", "css-local-equivalence"},
    {"ame-verification"}, channel,
]
theorem = "multi-user-channels/positive-results/proofs/13-universal-single-letter-test.md"
project = {0: theorem, 1: "multi-user-channels/paper/paper.tex", 2: theorem,
           4: "multi-user-channels/index-coding/manuscript/paper.tex",
           6: "mimo-ml-detection/paper/paper.tex"}
pinned = "https://github.com/anadim/information-theory/blob/afdd40a1ec3bff310383716546e023a02926839b/"
for full in (False, True):
    root = Path(__file__).parent
    if full:
        root /= "portfolio"
    expected = [channel] * 5
    sources = {i: project[i] for i in (0, 1, 2)}
    routes = {}
    if full:
        expected += [{"repair-prices", "skewness-distribution", "ame-verification"}]
        expected += portfolio[:-1] + [channel] * 3
        sources = {0: theorem, 1: theorem, 2: project[1], 3: theorem,
                   6: project[4], 8: project[6], 13: theorem}
        routes = {0: {1, 5, 12}, 1: {2, 3, 4, 13}, 4: {13}, 5: {6, 8, 10, 12}, 12: {13, 14}}
    with pdf.open(root / "proof/guide.pdf") as doc:
        assert len(doc) == len(expected)
        for i, (page, repos) in enumerate(zip(doc, expected)):
            assert abs(page.rect.width-842)<1 and abs(page.rect.height-595)<1
            urls = {item["uri"] for item in page.get_links() if "uri" in item}
            if i in routes:
                dests = {item.get("page") for item in page.get_links() if "uri" not in item}
                assert dests == routes[i], (i, dests)
            assert not any("/blob/" in u and ".pdf" in u for u in urls)
            pages = "https://tavisrudd.github.io/"
            if i == 0:
                assert pages+"channel-information-profiles/main.pdf" in urls
            if i == (13 if full else 4):
                assert pages+"channel-information-profiles/main.pdf#page=4" in urls
            if full and i == 4:
                assert pages+"channel-information-profiles/visual_proof/guide.pdf" in urls
            if full and i == 14:
                assert pages+"channel-information-profiles/main.pdf#page=8" in urls
            if full and i == 11:
                assert pages+"ame-verification/main.pdf#page=2" in urls
            foot = {item["uri"] for item in page.get_links() if item["from"].y0 > 510}
            need = {"https://github.com/tavisrudd/"+name for name in repos}
            if i in sources:
                need.add(pinned+sources[i])
            assert need <= foot, (i, need-foot)
            if i:
                assert "Our preprint" in page.get_text()
                assert f"{i}/{len(doc)-1}" in page.get_text()
        print(root.name, len(doc), "pages checked")
