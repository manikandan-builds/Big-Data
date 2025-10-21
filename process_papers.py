"""
Simple batch processing script for journal papers
Processes all PDF files from input directory using Spark
"""
import os
import sys
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import config
from paper_classifier import PaperClassifier
import shutil


def process_papers_batch():
    """Process all papers in the input directory"""
    
    # Create Spark session
    spark = SparkSession.builder \
        .appName(config.SPARK_APP_NAME) \
        .master(config.SPARK_MASTER) \
        .config("spark.sql.shuffle.partitions", "4") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("WARN")
    
    print("=" * 60)
    print("Spark Paper Classifier - Batch Processing")
    print("=" * 60)
    
    # Create directories
    input_path = os.path.abspath(config.INPUT_DIR)
    output_path = os.path.abspath(config.OUTPUT_BASE_DIR)
    
    os.makedirs(input_path, exist_ok=True)
    os.makedirs(output_path, exist_ok=True)
    
    print(f"Input Directory: {input_path}")
    print(f"Output Directory: {output_path}")
    print(f"Categories: {', '.join(config.CATEGORIES)}")
    print("=" * 60)
    
    # Get all PDF files
    pdf_files = [f for f in os.listdir(input_path) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print("\n⚠️  No PDF files found in input directory!")
        print(f"Please add PDF files to: {input_path}")
        spark.stop()
        return
    
    print(f"\n📚 Found {len(pdf_files)} PDF files to process")
    print("=" * 60)
    
    # Initialize classifier
    classifier = PaperClassifier()
    
    # Process each paper
    results = []
    for i, filename in enumerate(pdf_files, 1):
        paper_path = os.path.join(input_path, filename)
        
        print(f"\n[{i}/{len(pdf_files)}] Processing: {filename}")
        
        try:
            # Classify paper
            result = classifier.process_paper(paper_path)
            
            # Move file to appropriate category folder
            category = result['category']
            title = result['title']
            
            # Create safe filename from title
            safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_title = safe_title[:100]  # Limit length
            
            # Destination path
            dest_dir = os.path.join(output_path, category)
            os.makedirs(dest_dir, exist_ok=True)
            
            # Create unique filename
            base_name = f"{safe_title}_{filename}" if safe_title else filename
            dest_path = os.path.join(dest_dir, base_name)
            
            # Handle duplicate filenames
            counter = 1
            while os.path.exists(dest_path):
                name, ext = os.path.splitext(base_name)
                dest_path = os.path.join(dest_dir, f"{name}_{counter}{ext}")
                counter += 1
            
            # Copy file to destination
            shutil.copy2(paper_path, dest_path)
            
            result['destination_path'] = dest_path
            result['status'] = 'success'
            results.append(result)
            
            print(f"  ✓ Title: {title[:60]}...")
            print(f"  ✓ Category: {category} (confidence: {result['confidence']:.2f})")
            print(f"  ✓ Saved to: {dest_path}")
            
        except Exception as e:
            print(f"  ✗ Error: {e}")
            results.append({
                "filename": filename,
                "status": "error",
                "error": str(e)
            })
    
    # Summary
    print("\n" + "=" * 60)
    print("Processing Complete!")
    print("=" * 60)
    print(f"Total papers: {len(results)}")
    
    success_count = sum(1 for r in results if r.get('status') == 'success')
    error_count = len(results) - success_count
    
    print(f"✓ Successful: {success_count}")
    print(f"✗ Errors: {error_count}")
    
    # Category breakdown
    if success_count > 0:
        print("\nCategory Breakdown:")
        category_counts = {}
        for result in results:
            if result.get('status') == 'success':
                cat = result['category']
                category_counts[cat] = category_counts.get(cat, 0) + 1
        
        for category, count in sorted(category_counts.items()):
            print(f"  {category}: {count}")
    
    print("=" * 60)
    print(f"\n📁 Results saved to: {output_path}")
    
    spark.stop()


def watch_and_process():
    """Watch input directory and process new files"""
    print("=" * 60)
    print("Spark Paper Classifier - Watch Mode")
    print("=" * 60)
    
    input_path = os.path.abspath(config.INPUT_DIR)
    os.makedirs(input_path, exist_ok=True)
    
    print(f"Watching: {input_path}")
    print("Drop PDF files into this directory to process them.")
    print("Press Ctrl+C to stop\n")
    
    processed_files = set()
    classifier = None
    
    try:
        while True:
            # Get current PDF files
            current_files = set(f for f in os.listdir(input_path) if f.lower().endswith('.pdf'))
            
            # Find new files
            new_files = current_files - processed_files
            
            if new_files:
                print(f"\n📚 Detected {len(new_files)} new file(s)")
                
                # Initialize classifier if needed
                if classifier is None:
                    classifier = PaperClassifier()
                
                # Process new files
                for filename in new_files:
                    paper_path = os.path.join(input_path, filename)
                    
                    print(f"\nProcessing: {filename}")
                    
                    try:
                        # Classify paper
                        result = classifier.process_paper(paper_path)
                        
                        # Move file
                        category = result['category']
                        title = result['title']
                        
                        safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).strip()
                        safe_title = safe_title[:100]
                        
                        dest_dir = os.path.join(config.OUTPUT_BASE_DIR, category)
                        os.makedirs(dest_dir, exist_ok=True)
                        
                        base_name = f"{safe_title}_{filename}" if safe_title else filename
                        dest_path = os.path.join(dest_dir, base_name)
                        
                        counter = 1
                        while os.path.exists(dest_path):
                            name, ext = os.path.splitext(base_name)
                            dest_path = os.path.join(dest_dir, f"{name}_{counter}{ext}")
                            counter += 1
                        
                        shutil.copy2(paper_path, dest_path)
                        
                        print(f"  ✓ Title: {title[:60]}...")
                        print(f"  ✓ Category: {category} (confidence: {result['confidence']:.2f})")
                        print(f"  ✓ Saved to: {dest_path}")
                        
                        processed_files.add(filename)
                        
                    except Exception as e:
                        print(f"  ✗ Error: {e}")
                        processed_files.add(filename)  # Mark as processed to avoid retry
            
            # Wait before checking again
            time.sleep(2)
            
    except KeyboardInterrupt:
        print("\n\nStopping watch mode...")
        print("Goodbye!")


def main():
    """Main function"""
    if len(sys.argv) > 1 and sys.argv[1] == "--watch":
        watch_and_process()
    else:
        process_papers_batch()


if __name__ == "__main__":
    main()
