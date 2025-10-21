# Journal Paper Classifier with Spark Streaming & Kafka

A real-time journal paper classification system using **Spark Streaming**, **Kafka**, and **RAG (Retrieval-Augmented Generation)** to automatically categorize research papers into topic-based folders.

> 🚀 **Powered by Groq**: Ultra-fast LLM inference with free API tier! Get your free API key at [console.groq.com](https://console.groq.com)

## 🎯 Features

- **Real-time Processing**: Uses Spark Streaming to process papers as they arrive
- **Kafka Integration**: Scalable message queue for paper submission
- **RAG-based Classification**: Intelligent classification using embeddings and LLM
- **Automatic Organization**: Papers are automatically moved to category folders
- **Title Extraction**: Extracts paper titles using AI
- **Multiple Categories**: Supports Machine Learning, Deep Learning, Cloud Computing, IOT, and Big Data

## 📋 Categories

Papers are classified into the following categories:
- **Machine Learning**
- **Deep Learning**
- **Cloud Computing**
- **IOT** (Internet of Things)
- **Big Data**

## 🏗️ Architecture

```
PDF Papers → Kafka Producer → Kafka Topic → Spark Streaming Consumer → RAG Classifier → Category Folders
```

## 🔧 Prerequisites

1. **Python 3.8+**
2. **Apache Kafka** (running locally or remote)
3. **Apache Spark 3.5.0**
4. **Groq API Key** (for RAG classification)

### Install Kafka (Windows)

1. Download Kafka from [Apache Kafka Downloads](https://kafka.apache.org/downloads)
2. Extract to a directory (e.g., `C:\kafka`)
3. Start Zookeeper:
   ```powershell
   cd C:\kafka
   .\bin\windows\zookeeper-server-start.bat .\config\zookeeper.properties
   ```
4. Start Kafka (in a new terminal):
   ```powershell
   cd C:\kafka
   .\bin\windows\kafka-server-start.bat .\config\server.properties
   ```

### Create Kafka Topic

```powershell
cd C:\kafka
.\bin\windows\kafka-topics.bat --create --topic journal-papers --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1
```

## 📦 Installation

1. **Clone or navigate to the project directory**

2. **Install Python dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Edit `.env` and add your Groq API key:
     ```
     GROQ_API_KEY=your-groq-api-key-here
     ```

4. **Create output directories** (automatically created on first run):
   ```powershell
   python -c "import config"
   ```

## 🚀 Usage

### Step 1: Start the Spark Streaming Consumer

This will listen for papers from Kafka and classify them:

```powershell
python spark_streaming_consumer.py
```

You should see:
```
============================================================
Spark Streaming Paper Classifier Started
============================================================
Kafka Topic: journal-papers
Kafka Servers: localhost:9092
Output Directory: ./classified_papers
Categories: Machine Learning, Deep Learning, Cloud Computing, IOT, Big Data
============================================================

🚀 Streaming started! Waiting for papers...
Press Ctrl+C to stop
```

### Step 2: Submit Papers (in a new terminal)

**Submit a single paper**:
```powershell
python kafka_producer.py path/to/paper.pdf
```

**Submit all papers from a directory**:
```powershell
python kafka_producer.py path/to/papers/
```

### Step 3: Check Results

Papers will be automatically organized into folders:
```
classified_papers/
├── Machine Learning/
│   └── A_Novel_Approach_to_ML_paper1.pdf
├── Deep Learning/
│   └── CNN_for_Image_Classification_paper2.pdf
├── Cloud Computing/
│   └── Scalable_Cloud_Architecture_paper3.pdf
├── IOT/
│   └── Smart_Sensors_for_IoT_paper4.pdf
└── Big Data/
    └── Hadoop_MapReduce_Analysis_paper5.pdf
```

## 📊 Example Output

When a paper is processed, you'll see:

```
============================================================
Processing Batch ID: 0
============================================================

✓ Processed: research_paper.pdf
  Title: Deep Learning Approaches for Computer Vision Applications
  Category: Deep Learning (confidence: 0.92)
  Saved to: ./classified_papers/Deep Learning/Deep_Learning_Approaches_for_Computer_Vision_Applications_research_paper.pdf

============================================================
Batch 0 Summary:
  Total papers: 1
  Deep Learning: 1
============================================================
```

## 🔍 How It Works

1. **Paper Submission**: PDF papers are sent to Kafka via the producer
2. **Streaming Processing**: Spark Streaming consumes messages from Kafka
3. **Text Extraction**: PyPDF2 extracts text from the first few pages
4. **Title Extraction**: LLM extracts the paper title
5. **RAG Classification**:
   - Creates embeddings of paper content
   - Compares with category knowledge base
   - Uses LLM for final classification
6. **File Organization**: Paper is copied to the appropriate category folder

## ⚙️ Configuration

Edit `config.py` or `.env` to customize:

- **Kafka Settings**: Bootstrap servers, topic name, group ID
- **Spark Settings**: Master URL, app name
- **OpenAI Settings**: API key, model selection
- **Output Directory**: Where classified papers are saved
- **Categories**: Add or modify classification categories

## 🧪 Testing the Classifier

Test the classifier independently:

```powershell
python paper_classifier.py
```

## 📝 Project Structure

```
Big Data/
├── config.py                      # Configuration settings
├── paper_classifier.py            # RAG-based classifier
├── kafka_producer.py              # Kafka producer for papers
├── spark_streaming_consumer.py   # Spark Streaming consumer
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment variables template
├── README.md                      # This file
└── classified_papers/             # Output directory (created automatically)
    ├── Machine Learning/
    ├── Deep Learning/
    ├── Cloud Computing/
    ├── IOT/
    └── Big Data/
```

## 🔒 Security Notes

- **Never commit your `.env` file** with API keys
- Store API keys securely
- Use environment variables for sensitive configuration

## 🐛 Troubleshooting

### Kafka Connection Error
- Ensure Kafka and Zookeeper are running
- Check `KAFKA_BOOTSTRAP_SERVERS` in `.env`

### Groq API Error
- Verify your API key in `.env`
- Get your free API key from https://console.groq.com

### Spark Error
- Ensure Java 8 or 11 is installed
- Check Spark version compatibility

### PDF Extraction Error
- Ensure PDFs are not encrypted or password-protected
- Check file permissions

## 📚 Dependencies

- **PySpark**: Distributed computing framework
- **Kafka-Python**: Kafka client
- **LangChain**: RAG framework
- **Sentence-Transformers**: Text embeddings
- **FAISS**: Vector similarity search
- **PyPDF2**: PDF text extraction
- **Groq**: Fast LLM API

## 🎓 Use Cases

- **Academic Research**: Organize large collections of papers
- **Literature Review**: Automatically categorize papers by topic
- **Digital Libraries**: Real-time paper classification
- **Research Teams**: Collaborative paper management

## 📈 Performance

- Processes papers in real-time as they arrive
- Scalable with Kafka partitions
- Parallel processing with Spark
- Efficient vector similarity search with FAISS

## 🤝 Contributing

Feel free to enhance the system:
- Add more categories
- Improve classification accuracy
- Add metadata extraction
- Implement duplicate detection

## 📄 License

This project is for educational and research purposes.

## 🙏 Acknowledgments

- Apache Spark & Kafka communities
- LangChain framework
- OpenAI for LLM capabilities
- Sentence-Transformers for embeddings

---

**Happy Classifying! 📚🤖**
