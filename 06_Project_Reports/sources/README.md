# Report source files

The complete report, portfolio and research proposal source documents are stored in this directory as Markdown. The build script uses Pandoc and XeLaTeX with the shared preamble to create three PDF files in the parent directory.

Rebuild:

```bash
python 06_Project_Reports/sources/make_pdf_figures.py
python 06_Project_Reports/sources/build_reports.py
```

The PDFs must be rebuilt after changing the Markdown source or figures. The sources distinguish historical artifacts from new work that remains NOT YET RUN. No new HSNM/RSNM/WSNM values are included.

Binary PDF and rendered PNG assets are included in the Windows export overlay because this GitHub connector write path only supports UTF-8 text file contents.

## Evidence status legend

Evidence labels used in this directory are defined in the [repository glossary](../../docs/GLOSSARY.md#evidence-status-legend). Historical artefacts are retained source material; scripted checks validate software only; proposed work has not been run; planned work has no corresponding run.
