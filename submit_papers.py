"""
Simple script to submit papers for processing
Copies PDF files to the input directory for Spark Streaming to process
"""
import os
import sys
import shutil
import time
import config


def submit_paper(paper_path: str):
    """
    Submit a single paper by copying it to the input directory
    
    Args:
        paper_path: Path to the PDF file
    """
    if not os.path.exists(paper_path):
        print(f"Error: File not found: {paper_path}")
        return False
    
    if not paper_path.lower().endswith('.pdf'):
        print(f"Error: File must be a PDF: {paper_path}")
        return False
    
    filename = os.path.basename(paper_path)
    dest_path = os.path.join(config.INPUT_DIR, filename)
    
    # Handle duplicate filenames
    counter = 1
    base_name = filename
    while os.path.exists(dest_path):
        name, ext = os.path.splitext(base_name)
        dest_path = os.path.join(config.INPUT_DIR, f"{name}_{counter}{ext}")
        counter += 1
    
    try:
        shutil.copy2(paper_path, dest_path)
        print(f"✓ Submitted: {filename}")
        print(f"  Copied to: {dest_path}")
        return True
    except Exception as e:
        print(f"✗ Error submitting {filename}: {e}")
        return False


def submit_papers_from_directory(directory: str):
    """
    Submit all PDF files from a directory
    
    Args:
        directory: Directory containing PDF files
    """
    if not os.path.exists(directory):
        print(f"Error: Directory not found: {directory}")
        return
    
    pdf_files = [f for f in os.listdir(directory) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print(f"No PDF files found in {directory}")
        return
    
    print(f"\nFound {len(pdf_files)} PDF files")
    print("=" * 50)
    
    success_count = 0
    for pdf_file in pdf_files:
        paper_path = os.path.join(directory, pdf_file)
        if submit_paper(paper_path):
            success_count += 1
        time.sleep(0.1)  # Small delay between copies
    
    print("=" * 50)
    print(f"Successfully submitted {success_count}/{len(pdf_files)} papers")
    print(f"\nPapers are now in: {config.INPUT_DIR}")
    print("Spark Streaming will process them automatically!")


def main():
    """Main function for command-line usage"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python submit_papers.py <pdf_file_or_directory>")
        print("\nExamples:")
        print("  python submit_papers.py paper.pdf")
        print("  python submit_papers.py ./papers/")
        print("  python submit_papers.py C:\\Users\\Documents\\research_papers\\")
        print(f"\nInput directory: {config.INPUT_DIR}")
        sys.exit(1)
    
    path = sys.argv[1]
    
    print("=" * 60)
    print("Paper Submission Tool")
    print("=" * 60)
    print(f"Input Directory: {config.INPUT_DIR}")
    print("=" * 60)
    
    if os.path.isfile(path):
        # Submit single file
        submit_paper(path)
    elif os.path.isdir(path):
        # Submit all PDFs from directory
        submit_papers_from_directory(path)
    else:
        print(f"Error: {path} is not a valid file or directory")
        sys.exit(1)


if __name__ == "__main__":
    main()
