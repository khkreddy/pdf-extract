#!/usr/bin/env python3
"""
PDF Sentence Extractor
Extracts the first 50 sentences from all PDF files in a directory and saves to a text file.
"""

import os
import sys
import re
from pathlib import Path
import pdfplumber


def extract_sentences(text, max_sentences=50):
    """
    Extract sentences from text using simple sentence boundary detection.

    Args:
        text: Input text string
        max_sentences: Maximum number of sentences to extract

    Returns:
        List of sentences
    """
    # Clean up the text - remove excessive whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    # Split by sentence boundaries (., !, ?)
    # This regex looks for punctuation followed by space and capital letter or end of string
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)

    # Filter out very short "sentences" (likely false positives)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 10]

    return sentences[:max_sentences]


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file using pdfplumber.

    Args:
        pdf_path: Path to the PDF file

    Returns:
        Extracted text as string
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "
            return text.strip()
    except Exception as e:
        return f"Error extracting text: {str(e)}"


def find_pdf_files(directory):
    """
    Recursively find all PDF files in a directory.

    Args:
        directory: Root directory to search

    Returns:
        List of PDF file paths
    """
    pdf_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.lower().endswith('.pdf'):
                pdf_files.append(os.path.join(root, file))
    return sorted(pdf_files)


def process_pdfs(directory, output_file, max_sentences=50):
    """
    Process all PDFs in a directory and extract sentences to output file.

    Args:
        directory: Directory containing PDF files
        output_file: Output text file path
        max_sentences: Maximum number of sentences to extract per PDF
    """
    # Find all PDF files
    pdf_files = find_pdf_files(directory)

    if not pdf_files:
        print(f"No PDF files found in {directory}")
        return

    print(f"Found {len(pdf_files)} PDF file(s)")
    print(f"Extracting sentences and saving to {output_file}...\n")

    # Process each PDF
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for idx, pdf_path in enumerate(pdf_files, 1):
            print(f"Processing [{idx}/{len(pdf_files)}]: {os.path.basename(pdf_path)}")

            # Write file information
            outfile.write("=" * 80 + "\n")
            outfile.write(f"File Name: {os.path.basename(pdf_path)}\n")
            outfile.write(f"File Location: {os.path.abspath(pdf_path)}\n")
            outfile.write("-" * 80 + "\n")

            # Extract text from PDF
            text = extract_text_from_pdf(pdf_path)

            if text.startswith("Error"):
                outfile.write(f"{text}\n")
            else:
                # Extract sentences
                sentences = extract_sentences(text, max_sentences)

                if sentences:
                    outfile.write(f"Extracted {len(sentences)} sentence(s):\n\n")
                    for i, sentence in enumerate(sentences, 1):
                        outfile.write(f"{i}. {sentence}\n\n")
                else:
                    outfile.write("No sentences could be extracted from this PDF.\n")

            outfile.write("=" * 80 + "\n\n")

    print(f"\n✓ Extraction complete! Results saved to: {output_file}")


def main():
    """Main function to run the script."""
    print("PDF Sentence Extractor")
    print("=" * 80)

    # Get directory from command line or prompt user
    if len(sys.argv) > 1:
        directory = sys.argv[1]
    else:
        directory = input("Enter the directory path containing PDF files: ").strip()

    # Validate directory
    if not os.path.isdir(directory):
        print(f"Error: '{directory}' is not a valid directory.")
        sys.exit(1)

    # Get output file name
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    else:
        output_file = input("Enter output file name (default: pdf_extracts.txt): ").strip()
        if not output_file:
            output_file = "pdf_extracts.txt"

    # Ensure output file has .txt extension
    if not output_file.endswith('.txt'):
        output_file += '.txt'

    # Process PDFs
    try:
        process_pdfs(directory, output_file, max_sentences=50)
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
