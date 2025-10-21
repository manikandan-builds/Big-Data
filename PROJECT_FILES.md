# Project Files - Spark Streaming Only

## 📁 Clean Project Structure

```
Big Data/
│
├── Core Application Files (Required)
│   ├── spark_streaming_consumer.py  # Main application - monitors input folder
│   ├── paper_classifier.py          # RAG-based classifier with Groq
│   ├── config.py                    # Configuration settings
│   └── submit_papers.py             # Helper to submit papers
│
├── Configuration Files (Required)
│   ├── .env                         # Your API keys (not in git)
│   ├── requirements.txt             # Python dependencies
│   └── .git/                        # Git repository
│
├── Testing (Optional)
│   └── test_classifier.py           # Test classifier standalone
│
├── Documentation (Optional)
│   ├── README.md                    # Complete guide
│   ├── QUICKSTART.md                # Quick start guide
│   ├── USAGE_GUIDE.md               # Detailed usage
│   ├── RUN_INSTRUCTIONS.md          # How to run
│   └── PROJECT_FILES.md             # This file
│
├── Helper Scripts (Optional)
│   └── start_system.bat             # Quick start script (Windows)
│
└── Runtime Directories (Auto-created)
    ├── input_papers/                # Drop PDF files here
    ├── classified_papers/           # Results appear here
    │   ├── Machine Learning/
    │   ├── Deep Learning/
    │   ├── Cloud Computing/
    │   ├── IOT/
    │   └── Big Data/
    ├── checkpoint/                  # Spark checkpoints
    └── __pycache__/                 # Python cache
```

## ✅ Essential Files Only

**To run the system, you only need:**

1. `spark_streaming_consumer.py` - Main application
2. `paper_classifier.py` - Classifier
3. `config.py` - Configuration
4. `requirements.txt` - Dependencies
5. `.env` - Your Groq API key

**Everything else is optional!**

## 🗑️ Removed Files (Kafka-related)

- ❌ `kafka_producer.py` - Not needed anymore
- ❌ `setup_kafka.bat` - Not needed anymore
- ❌ `WORKFLOW.md` - Outdated (was Kafka-based)
- ❌ `SETUP_COMPLETE.bat` - Outdated (was Kafka setup)

## 📊 File Count

- **Core files**: 4 Python files
- **Config files**: 2 files
- **Documentation**: 5 Markdown files
- **Helper scripts**: 1 batch file
- **Total**: 12 files (excluding runtime directories)

## 🎯 Minimal Setup

If you want the absolute minimum:

```
Big Data/
├── spark_streaming_consumer.py
├── paper_classifier.py
├── config.py
├── requirements.txt
└── .env
```

That's all you need to run!

---

**Clean and simple!** 🚀
