set -eu
cd visual_proof
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for pass in 1 2; do
  pdflatex -halt-on-error -interaction=nonstopmode -file-line-error \
    -output-directory="$work" guide.tex >"$work/build.log" ||
    { tail -12 "$work/build.log"; exit 1; }
done
if grep -m 10 -E 'Overfull|Underfull|Warning|Missing character' "$work/guide.log"; then exit 1; fi
test "$(pdfinfo "$work/guide.pdf" | awk '/^Pages:/{print $2}')" = 5
mkdir "$work/pages"
pdftoppm -png -r 180 "$work/guide.pdf" "$work/pages/page"
case "$1" in
  guide-update)
    mkdir -p pages
    cp "$work/guide.pdf" guide.pdf
    cp "$work"/pages/*.png pages/ ;;
  guide-check) ;;
  *) exit 2 ;;
esac
cmp guide.pdf "$work/guide.pdf"
diff -qr pages "$work/pages"
