"""
Configuration file for Spark Streaming + Kafka + RAG system
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Kafka Configuration
KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
KAFKA_TOPIC = os.getenv('KAFKA_TOPIC', 'journal-papers')
KAFKA_GROUP_ID = os.getenv('KAFKA_GROUP_ID', 'paper-classifier-group')

# Spark Configuration
SPARK_APP_NAME = "JournalPaperClassifier"
SPARK_MASTER = os.getenv('SPARK_MASTER', 'local[*]')

# RAG Configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')  # Set your Groq API key
EMBEDDING_MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
LLM_MODEL = 'mixtral-8x7b-32768'  # Groq model

# Classification Categories
CATEGORIES = [
    "Machine Learning",
    "Deep Learning",
    "Cloud Computing",
    "IOT",
    "Big Data"
]

# Output Directory
OUTPUT_BASE_DIR = os.getenv('OUTPUT_BASE_DIR', './classified_papers')

# Create category folders
for category in CATEGORIES:
    os.makedirs(os.path.join(OUTPUT_BASE_DIR, category), exist_ok=True)
