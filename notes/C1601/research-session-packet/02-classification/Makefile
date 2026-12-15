.PHONY: pdf verify companion clean

pdf:
	pdflatex -interaction=nonstopmode -halt-on-error classification.tex
	pdflatex -interaction=nonstopmode -halt-on-error classification.tex

verify:
	python verify.py

companion:
	$(MAKE) -C companion verify

clean:
	rm -f classification.aux classification.log classification.out
