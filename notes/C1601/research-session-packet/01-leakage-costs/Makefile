.PHONY: paper verify

paper:
	pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
	pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex

verify:
	OPENBLAS_NUM_THREADS=1 python3 verify.py > verification-results.txt
	OPENBLAS_NUM_THREADS=1 python3 verify_transport.py > transport-results.txt
