"""
Kafka Producer for submitting journal papers
Sends paper file paths to Kafka topic for processing
"""
import json
import os
import sys
from kafka import KafkaProducer
from kafka.errors import KafkaError
import config
import time


class PaperProducer:
    """
    Kafka producer for sending paper file paths to processing queue
    """
    
    def __init__(self):
        """Initialize Kafka producer"""
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=config.KAFKA_BOOTSTRAP_SERVERS,
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                key_serializer=lambda k: k.encode('utf-8') if k else None,
                acks='all',
                retries=3,
                max_in_flight_requests_per_connection=1
            )
            print(f"Connected to Kafka at {config.KAFKA_BOOTSTRAP_SERVERS}")
        except Exception as e:
            print(f"Error connecting to Kafka: {e}")
            raise
    
    def send_paper(self, paper_path: str, metadata: dict = None):
        """
        Send a paper to Kafka for processing
        
        Args:
            paper_path: Path to the PDF file
            metadata: Optional metadata about the paper
        """
        if not os.path.exists(paper_path):
            print(f"Error: File not found: {paper_path}")
            return False
        
        message = {
            "paper_path": os.path.abspath(paper_path),
            "filename": os.path.basename(paper_path),
            "timestamp": time.time(),
            "metadata": metadata or {}
        }
        
        try:
            # Send to Kafka
            future = self.producer.send(
                config.KAFKA_TOPIC,
                key=os.path.basename(paper_path),
                value=message
            )
            
            # Wait for confirmation
            record_metadata = future.get(timeout=10)
            
            print(f"✓ Sent: {os.path.basename(paper_path)}")
            print(f"  Topic: {record_metadata.topic}")
            print(f"  Partition: {record_metadata.partition}")
            print(f"  Offset: {record_metadata.offset}")
            
            return True
            
        except KafkaError as e:
            print(f"✗ Error sending paper: {e}")
            return False
    
    def send_papers_from_directory(self, directory: str):
        """
        Send all PDF files from a directory to Kafka
        
        Args:
            directory: Directory containing PDF files
        """
        if not os.path.exists(directory):
            print(f"Error: Directory not found: {directory}")
            return
        
        pdf_files = [f for f in os.listdir(directory) if f.endswith('.pdf')]
        
        if not pdf_files:
            print(f"No PDF files found in {directory}")
            return
        
        print(f"\nFound {len(pdf_files)} PDF files")
        print("=" * 50)
        
        success_count = 0
        for pdf_file in pdf_files:
            paper_path = os.path.join(directory, pdf_file)
            if self.send_paper(paper_path):
                success_count += 1
            time.sleep(0.1)  # Small delay between messages
        
        print("=" * 50)
        print(f"Successfully sent {success_count}/{len(pdf_files)} papers")
    
    def close(self):
        """Close the producer"""
        if self.producer:
            self.producer.flush()
            self.producer.close()
            print("\nProducer closed")


def main():
    """Main function for command-line usage"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python kafka_producer.py <pdf_file_or_directory>")
        print("\nExamples:")
        print("  python kafka_producer.py paper.pdf")
        print("  python kafka_producer.py ./papers/")
        sys.exit(1)
    
    path = sys.argv[1]
    
    try:
        producer = PaperProducer()
        
        if os.path.isfile(path):
            # Send single file
            producer.send_paper(path)
        elif os.path.isdir(path):
            # Send all PDFs from directory
            producer.send_papers_from_directory(path)
        else:
            print(f"Error: {path} is not a valid file or directory")
        
        producer.close()
        
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
        producer.close()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
