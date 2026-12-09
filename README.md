# PageSnap

## Project overview
PageSnap is a web-based application developed to split double-page spreads into two individual pages.
It allows users to split the pages of their PDF efficiently.
The main purpose of this project is to remove manual splitting and enable users to split the pages of pdf quickly.

This project is developed using Python, Streamlit and PyMuPDF
## Deployed Project
[Click Here to Visit My Project](https://pagesnap.streamlit.app/)

## Problem Statement
Some PDF documents contain double-page spreads, where two pages are placed side by side within a single PDF page. This can create difficulties when printing, reduce readability, and make document navigation less convenient.

Manually splitting these pages can be time-consuming, especially when a document contains multiple double-page spreads.

Manual splitting process:

Open the PDF.

Search for pages containing double-page spreads.

Split each identified page manually.

Repeat the process for every double-page spread.

Convert or export the modified document back into PDF format.

### PageSnap automates the process of splitting double-page spreads in PDF documents. It uses a predefined page-width threshold to identify pages that may contain double-page spreads and splits those pages into separate pages.


Usage Instructions: 
- Upload the PDF
- Click Process PDF
- Then Download it

## Technologies used
- Python
- Streamlit
- PyMuPDF

## Features
- Split pages into 2 pages.
- Does not require manual splitting.
- Fully automated.
- Free to use.
- Easy to navigate.
- Handles PDFs with 500 or more pages.

## Output screenshots

- Input 
## Output Screenshots

### Input
![Input Image](pdf%20splitter/outputs/image.png)

### Output
![Page 1](pdf%20splitter/outputs/image%20copy.png)
![Page 2](pdf%20splitter/outputs/image%20copy%202.png)


## Known limitations
- Does not work on encrypted and corrupted PDFs
- Potential loss of hyperlinks and annotations.
- Single-file processing.
- Not for triple-page spread

## Installation instructions
Clone the repository.
``` bash
git clone <https://github.com/taoos12/PageSnap.git>
```

Navigate to the project directory.
```bash
cd <pdf splitter/frontend/>
```

Create a virtual environment.
```bash
python -m venv venv
```

Install dependencies using requirements.txt.
```bash
python -m pip install -r requirements.txt
```
Run the Streamlit application.
```bash
streamlit run app.py
```
