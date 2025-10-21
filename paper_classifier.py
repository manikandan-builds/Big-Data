"""
RAG-based Paper Classifier using LangChain and Groq
Extracts title from journal papers and classifies them into categories
"""
import os
import json
from typing import Dict, List, Tuple
from PyPDF2 import PdfReader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
# from langchain_community.text_splitter import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
# from langchain.chains import RetrievalQA
# from langchain.prompts import PromptTemplate
from langchain.schema import Document
import config


class PaperClassifier:
    """
    RAG-based classifier for journal papers
    """
    
    def __init__(self):
        """Initialize the classifier with embeddings and LLM"""
        self.categories = config.CATEGORIES
        self.embeddings = HuggingFaceEmbeddings(
            model_name=config.EMBEDDING_MODEL
        )
        
        # Initialize Groq LLM
        if config.GROQ_API_KEY:
            self.llm = ChatGroq(
                model_name=config.LLM_MODEL,
                temperature=0,
                groq_api_key=config.GROQ_API_KEY
            )
        else:
            self.llm = None
            print("Warning: Groq API key not set. Using fallback classification.")
        
        # Create knowledge base for categories
        self.vector_store = self._create_category_knowledge_base()
    
    def _create_category_knowledge_base(self):
        """Create a vector store with category descriptions"""
        category_descriptions = [
            Document(
                page_content="Machine Learning: supervised learning, unsupervised learning, "
                "classification, regression, clustering, decision trees, random forests, "
                "SVM, neural networks basics, feature engineering, model training",
                metadata={"category": "Machine Learning"}
            ),
            Document(
                page_content="Deep Learning: neural networks, CNN, RNN, LSTM, GRU, transformers, "
                "attention mechanisms, GANs, autoencoders, deep neural networks, "
                "backpropagation, gradient descent, computer vision, NLP with deep learning",
                metadata={"category": "Deep Learning"}
            ),
            Document(
                page_content="Cloud Computing: AWS, Azure, Google Cloud, cloud infrastructure, "
                "virtualization, containerization, Docker, Kubernetes, serverless, "
                "cloud storage, cloud security, distributed computing, scalability",
                metadata={"category": "Cloud Computing"}
            ),
            Document(
                page_content="IOT: Internet of Things, sensors, actuators, embedded systems, "
                "MQTT, edge computing, smart devices, wireless communication, "
                "IoT protocols, smart home, industrial IoT, wearables, connectivity",
                metadata={"category": "IOT"}
            ),
            Document(
                page_content="Big Data: Hadoop, Spark, MapReduce, data processing, "
                "distributed systems, data analytics, data warehousing, NoSQL, "
                "data mining, stream processing, batch processing, data lakes, ETL",
                metadata={"category": "Big Data"}
            )
        ]
        
        vector_store = FAISS.from_documents(
            category_descriptions,
            self.embeddings
        )
        return vector_store
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF file"""
        try:
            reader = PdfReader(pdf_path)
            text = ""
            # Extract first few pages for title and abstract
            for page in reader.pages[:3]:
                text += page.extract_text()
            return text
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return ""
    
    def extract_title(self, text: str) -> str:
        """Extract title from paper text using LLM"""
        if not self.llm:
            # Fallback: use first non-empty line
            lines = text.split('\n')
            for line in lines:
                if line.strip() and len(line.strip()) > 10:
                    return line.strip()[:200]
            return "Unknown Title"
        
        try:
            prompt = f"""Extract the title of this research paper. 
            Return ONLY the title, nothing else.
            
            Paper text (first 500 characters):
            {text[:500]}
            
            Title:"""
            
            response = self.llm.predict(prompt)
            return response.strip()
        except Exception as e:
            print(f"Error extracting title: {e}")
            # Fallback
            lines = text.split('\n')
            for line in lines:
                if line.strip() and len(line.strip()) > 10:
                    return line.strip()[:200]
            return "Unknown Title"
    
    def classify_paper(self, text: str, title: str) -> Tuple[str, float]:
        """
        Classify paper into one of the predefined categories
        Returns: (category, confidence_score)
        """
        if not self.llm:
            # Fallback: use keyword matching
            return self._fallback_classification(text, title)
        
        try:
            # Use RAG to find most relevant category
            query = f"Title: {title}\n\nAbstract/Content: {text[:1000]}"
            
            # Get relevant category descriptions
            docs = self.vector_store.similarity_search_with_score(query, k=2)
            
            # Use LLM to make final classification
            prompt = f"""You are a research paper classifier. Classify the following paper into EXACTLY ONE category.
            
            Available categories: {', '.join(self.categories)}
            
            Paper Title: {title}
            
            Paper Content (excerpt):
            {text[:1500]}
            
            Based on the title and content, classify this paper into the most appropriate category.
            Respond with ONLY the category name from the list above, nothing else.
            
            Category:"""
            
            response = self.llm.predict(prompt)
            category = response.strip()
            
            # Validate category
            if category not in self.categories:
                # Find closest match
                for cat in self.categories:
                    if cat.lower() in category.lower():
                        category = cat
                        break
                else:
                    # Use the most similar category from vector search
                    category = docs[0][0].metadata['category']
            
            # Calculate confidence based on similarity score
            confidence = 1.0 / (1.0 + docs[0][1]) if docs else 0.5
            
            return category, confidence
            
        except Exception as e:
            print(f"Error in classification: {e}")
            return self._fallback_classification(text, title)
    
    def _fallback_classification(self, text: str, title: str) -> Tuple[str, float]:
        """Fallback classification using keyword matching"""
        combined_text = (title + " " + text[:2000]).lower()
        
        keyword_scores = {
            "Machine Learning": ["machine learning", "supervised", "unsupervised", 
                                "classification", "regression", "svm", "random forest"],
            "Deep Learning": ["deep learning", "neural network", "cnn", "rnn", 
                             "lstm", "transformer", "attention", "gan"],
            "Cloud Computing": ["cloud", "aws", "azure", "kubernetes", "docker", 
                               "serverless", "virtualization"],
            "IOT": ["iot", "internet of things", "sensor", "embedded", 
                   "mqtt", "edge computing", "smart device"],
            "Big Data": ["big data", "hadoop", "spark", "mapreduce", 
                        "distributed", "data processing", "nosql"]
        }
        
        scores = {}
        for category, keywords in keyword_scores.items():
            score = sum(1 for keyword in keywords if keyword in combined_text)
            scores[category] = score
        
        best_category = max(scores, key=scores.get)
        max_score = scores[best_category]
        confidence = min(max_score / 3.0, 1.0) if max_score > 0 else 0.3
        
        return best_category, confidence
    
    def process_paper(self, pdf_path: str) -> Dict:
        """
        Process a paper: extract title and classify
        Returns: dict with title, category, confidence, and file path
        """
        # Extract text
        text = self.extract_text_from_pdf(pdf_path)
        
        if not text:
            return {
                "title": "Error: Could not extract text",
                "category": "Unknown",
                "confidence": 0.0,
                "original_path": pdf_path,
                "error": "Failed to extract text from PDF"
            }
        
        # Extract title
        title = self.extract_title(text)
        
        # Classify
        category, confidence = self.classify_paper(text, title)
        
        return {
            "title": title,
            "category": category,
            "confidence": confidence,
            "original_path": pdf_path,
            "text_preview": text[:500]
        }


if __name__ == "__main__":
    # Test the classifier
    classifier = PaperClassifier()
    print("Paper Classifier initialized successfully!")
    print(f"Categories: {classifier.categories}")
