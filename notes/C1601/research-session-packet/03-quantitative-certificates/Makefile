.PHONY: pdf verify clean

pdf:
	pdflatex -interaction=nonstopmode -halt-on-error certificates.tex
	pdflatex -interaction=nonstopmode -halt-on-error certificates.tex

verify:
	OPENBLAS_NUM_THREADS=1 python verify.py

clean:
	rm -f certificates.aux certificates.log certificates.out
