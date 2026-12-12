#!/bin/sh
# Rebuild one document at a time, leaving the reference PDFs intact.
set -eu
cd "$(dirname "$0")/../tex"
export SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1 TZ=UTC
compile_vw_document() {
    "$@" latexmk -xelatex -cd -interaction=nonstopmode -halt-on-error -file-line-error -outdir=.aux "$entry.tex"
}
if [ "$#" -eq 0 ]; then
    set -- paper-en paper-zh significance-en significance-zh
fi
for entry do
    case "$entry" in
        paper-en|paper-zh|significance-en|significance-zh) ;;
        *) printf '%s\n' "Unknown document $entry" >&2; exit 2 ;;
    esac
    if [ -n "${TEX_LOCK:-}" ]; then
        compile_vw_document /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12
    else
        compile_vw_document
    fi
done
