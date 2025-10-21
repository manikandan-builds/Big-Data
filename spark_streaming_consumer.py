"""
Spark Streaming Consumer with Kafka Integration
Processes journal papers using RAG-based classification
"""
import json
import os
import shutil
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, udf
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, MapType
import config
from paper_classifier import PaperClassifier


class SparkPaperProcessor:
    """
    Spark Streaming processor for journal papers
    """
    
    def __init__(self):
        """Initialize Spark session and classifier"""
        # Create Spark session
        self.spark = SparkSession.builder \
            .appName(config.SPARK_APP_NAME) \
            .master(config.SPARK_MASTER) \
            .config("spark.jars.packages", 
                   "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0") \
            .config("spark.streaming.stopGracefullyOnShutdown", "true") \
            .config("spark.sql.streaming.schemaInference", "true") \
            .getOrCreate()
        
        self.spark.sparkContext.setLogLevel("WARN")
        
        print("=" * 60)
        print("Spark Streaming Paper Classifier Started")
        print("=" * 60)
        print(f"Kafka Topic: {config.KAFKA_TOPIC}")
        print(f"Kafka Servers: {config.KAFKA_BOOTSTRAP_SERVERS}")
        print(f"Output Directory: {config.OUTPUT_BASE_DIR}")
        print(f"Categories: {', '.join(config.CATEGORIES)}")
        print("=" * 60)
        
        # Initialize classifier (will be used in UDF)
        self.classifier = None
    
    def process_paper_batch(self, paper_path: str, filename: str) -> dict:
        """
        Process a single paper: classify and move to appropriate folder
        This function will be called for each paper in the stream
        """
        # Initialize classifier if not already done (lazy initialization)
        if self.classifier is None:
            self.classifier = PaperClassifier()
        
        try:
            # Process the paper
            result = self.classifier.process_paper(paper_path)
            
            # Move file to appropriate category folder
            category = result['category']
            title = result['title']
            
            # Create safe filename from title
            safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_title = safe_title[:100]  # Limit length
            
            # Destination path
            dest_dir = os.path.join(config.OUTPUT_BASE_DIR, category)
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
            
            print(f"\n✓ Processed: {filename}")
            print(f"  Title: {title[:80]}...")
            print(f"  Category: {category} (confidence: {result['confidence']:.2f})")
            print(f"  Saved to: {dest_path}")
            
            return result
            
        except Exception as e:
            print(f"\n✗ Error processing {filename}: {e}")
            return {
                "title": "Error",
                "category": "Unknown",
                "confidence": 0.0,
                "original_path": paper_path,
                "status": "error",
                "error": str(e)
            }
    
    def start_streaming(self):
        """Start Spark Streaming from Kafka"""
        
        # Define schema for incoming messages
        schema = StructType([
            StructField("paper_path", StringType(), True),
            StructField("filename", StringType(), True),
            StructField("timestamp", DoubleType(), True),
            StructField("metadata", MapType(StringType(), StringType()), True)
        ])
        
        # Read from Kafka
        df = self.spark \
            .readStream \
            .format("kafka") \
            .option("kafka.bootstrap.servers", config.KAFKA_BOOTSTRAP_SERVERS) \
            .option("subscribe", config.KAFKA_TOPIC) \
            .option("startingOffsets", "latest") \
            .option("failOnDataLoss", "false") \
            .load()
        
        # Parse JSON messages
        parsed_df = df.select(
            from_json(col("value").cast("string"), schema).alias("data")
        ).select("data.*")
        
        # Process each paper using foreachBatch
        def process_batch(batch_df, batch_id):
            """Process each batch of papers"""
            print(f"\n{'='*60}")
            print(f"Processing Batch ID: {batch_id}")
            print(f"{'='*60}")
            
            # Collect papers from batch
            papers = batch_df.collect()
            
            if not papers:
                print("No papers in this batch")
                return
            
            # Initialize classifier for this batch
            classifier = PaperClassifier()
            
            results = []
            for row in papers:
                paper_path = row['paper_path']
                filename = row['filename']
                
                # Process paper
                result = self.process_paper_batch(paper_path, filename)
                results.append(result)
            
            # Summary
            print(f"\n{'='*60}")
            print(f"Batch {batch_id} Summary:")
            print(f"  Total papers: {len(results)}")
            
            category_counts = {}
            for result in results:
                cat = result['category']
                category_counts[cat] = category_counts.get(cat, 0) + 1
            
            for category, count in category_counts.items():
                print(f"  {category}: {count}")
            print(f"{'='*60}\n")
        
        # Start streaming query
        query = parsed_df \
            .writeStream \
            .foreachBatch(process_batch) \
            .outputMode("append") \
            .option("checkpointLocation", "./checkpoint") \
            .start()
        
        print("\n🚀 Streaming started! Waiting for papers...")
        print("Press Ctrl+C to stop\n")
        
        try:
            query.awaitTermination()
        except KeyboardInterrupt:
            print("\n\nStopping stream...")
            query.stop()
            self.spark.stop()
            print("Stream stopped successfully")


def main():
    """Main function"""
    try:
        processor = SparkPaperProcessor()
        processor.start_streaming()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
