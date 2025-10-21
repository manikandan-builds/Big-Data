"""
Configuration file for Spark Streaming + RAG system
"""
import os
from dotenv import load_dotenv

load_dotenv()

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

# Input Directory (where you drop PDF files)
INPUT_DIR = os.getenv('INPUT_DIR', './input_papers')

# Output Directory
OUTPUT_BASE_DIR = os.getenv('OUTPUT_BASE_DIR', './classified_papers')

# Create input directory
os.makedirs(INPUT_DIR, exist_ok=True)

# Create category folders
for category in CATEGORIES:
    os.makedirs(os.path.join(OUTPUT_BASE_DIR, category), exist_ok=True)
