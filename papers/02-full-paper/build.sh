set -e
cd /home/claude/rd
for f in md/*.md; do cp $f mdw/$(basename $f); done; python3 autowidth.py mdw/*.md
for f in r1 r2 r3 r4 r5 r6 r7 r8 r9 r10 r11 r12 appendix; do cat mdw/$f.md; printf '\n\n'; done > paper_body.md
pandoc paper_body.md -o paper.tex -s --number-sections --no-highlight --columns=30 --toc-depth=2 \
  -V documentclass=article -V fontsize=11pt -V papersize=a4 -V geometry:margin=26mm -V colorlinks=true \
  -H header.tex -B before.tex --lua-filter=/dev/null 2>/dev/null || pandoc paper_body.md -o paper.tex -s --number-sections --no-highlight -V documentclass=article -V fontsize=11pt -V papersize=a4 -V geometry:margin=26mm -H header.tex -B before.tex
pdflatex -interaction=nonstopmode paper.tex >/tmp/rd1.log 2>&1 || true
pdflatex -interaction=nonstopmode paper.tex >/tmp/rd2.log 2>&1 || true
grep -E "^!|Overfull|Undefined" /tmp/rd2.log | head -15
pdfinfo paper.pdf | grep Pages
