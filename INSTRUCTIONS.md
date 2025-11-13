# PDF Sentence Extractor - Running Instructions

## Prerequisites

This script requires Python 3.6 or higher and the `pdfplumber` library.

## Installation Steps

### 1. Install pdfplumber

Run the following command in your WSL Linux terminal:

```bash
pip install pdfplumber
```

Or if you're using Python 3 specifically:

```bash
pip3 install pdfplumber
```

### 2. Make the script executable (optional)

```bash
chmod +x extract_pdf_sentences.py
```

## Running the Script

### Option 1: Interactive Mode (Easiest)

Simply run the script and it will prompt you for the directory:

```bash
python3 extract_pdf_sentences.py
```

Then:
1. Enter the directory path containing your PDF files
2. Enter the output file name (or press Enter for default: `pdf_extracts.txt`)

### Option 2: Command Line Arguments

Provide the directory path and optionally the output file name:

```bash
python3 extract_pdf_sentences.py /path/to/your/pdf/directory
```

Or with custom output file:

```bash
python3 extract_pdf_sentences.py /path/to/your/pdf/directory my_output.txt
```

## Examples

### Example 1: Scan Documents folder
```bash
python3 extract_pdf_sentences.py ~/Documents
```

### Example 2: Scan specific folder with custom output
```bash
python3 extract_pdf_sentences.py /mnt/c/Users/YourName/Documents/PDFs pdf_summary.txt
```

### Example 3: Scan current directory
```bash
python3 extract_pdf_sentences.py .
```

## Output Format

The script will create a text file with the following format for each PDF:

```
================================================================================
File Name: example.pdf
File Location: /full/path/to/example.pdf
--------------------------------------------------------------------------------
Extracted 50 sentence(s):

1. First sentence from the PDF.

2. Second sentence from the PDF.

...

50. Fiftieth sentence from the PDF.

================================================================================
```

## Features

- ✓ Recursively scans all subdirectories
- ✓ Extracts up to 50 sentences per PDF
- ✓ Shows progress while processing
- ✓ Includes file name and full path for each PDF
- ✓ Works on WSL Linux
- ✓ Handles errors gracefully

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pdfplumber'"
**Solution:** Install pdfplumber using `pip3 install pdfplumber`

### Issue: "Permission denied"
**Solution:** Make sure you have read permissions for the PDF directory

### Issue: Some PDFs show "Error extracting text"
**Solution:** Some PDFs may be scanned images or encrypted. The script will note this and continue with other files.

## Notes

- The script processes ALL PDF files found in the directory and its subdirectories
- If a PDF has fewer than 50 sentences, all available sentences will be extracted
- Very short text fragments (less than 10 characters) are filtered out
- The script uses simple sentence boundary detection (periods, exclamation marks, question marks)
