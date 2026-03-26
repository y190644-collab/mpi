#
# Makefile for acmart package
#
# This file is in public domain
#
# $Id: Makefile,v 1.10 2016/04/14 21:55:57 boris Exp $
#

PACKAGE=acmart

SAMPLES = \
	main.tex 


PDF = ${SAMPLES:%.tex=%.pdf}

all:  ${PDF}

%.pdf:  %.tex   $(PACKAGE).cls *.tex  *.bib
	pdflatex $<
	- bibtex $*
	pdflatex $<
	pdflatex $<
	#open *.pdf
	while ( grep -q '^LaTeX Warning: Label(s) may have changed' $*.log) \
	do pdflatex $<; done


.PRECIOUS:  $(PACKAGE).cfg $(PACKAGE).cls


clean:
	$(RM) *.log *.aux *.bbl *.blg \
i	*.dvi *.ps *.thm *.tgz *.zip *.rpi *.out ${PDF}

distclean: clean
	$(RM) $(PDF) *-converted-to.pdf

#
# Archive for the distribution. Includes typeset documentation
#
archive:  all clean
	tar -C .. -czvf $(PACKAGE).tgz --exclude '*~' --exclude '*.tgz' --exclude '*.zip'  --exclude CVS --exclude '.git*' $(PACKAGE) 

zip:  all clean
	zip -r  $(PACKAGE).zip * -x '*~' -x '*.tgz' -x '*.zip' -x CVS -x 'CVS/*'
