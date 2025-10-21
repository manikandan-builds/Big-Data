# Quick Start Guide

Get the Journal Paper Classifier running in 5 minutes!

## 🚀 Quick Setup

### 1. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and add your OpenAI API key:

```powershell
copy .env.example .env
notepad .env
```

Add your API key:
```
GROQ_API_KEY=gsk_your-key-here
```

### 3. Start Kafka

**Terminal 1 - Start Zookeeper:**
```powershell
cd C:\kafka
.\bin\windows\zookeeper-server-start.bat .\config\zookeeper.properties
```

**Terminal 2 - Start Kafka:**
```powershell
cd C:\kafka
.\bin\windows\kafka-server-start.bat .\config\server.properties
```

**Terminal 3 - Create Topic:**
```powershell
cd C:\kafka
.\bin\windows\kafka-topics.bat --create --topic journal-papers --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1
```

### 4. Start the Classifier

**Terminal 4 - Start Spark Streaming:**
```powershell
python spark_streaming_consumer.py
```

### 5. Submit Papers

**Terminal 5 - Send Papers:**
```powershell
# Single paper
python kafka_producer.py path/to/paper.pdf

# All papers in a folder
python kafka_producer.py path/to/papers/
```

## 📊 Check Results

Papers will be organized in `classified_papers/` folder:

```
classified_papers/
├── Machine Learning/
├── Deep Learning/
├── Cloud Computing/
├── IOT/
└── Big Data/
```

## 🧪 Test Without Kafka

Test the classifier independently:

```powershell
python test_classifier.py
```

## 🛠️ Using Helper Scripts

### Windows Batch Scripts

**Start the system:**
```powershell
start_system.bat
```

**Setup Kafka topics:**
```powershell
setup_kafka.bat
```

## ⚡ One-Command Start (After Kafka is Running)

```powershell
python spark_streaming_consumer.py
```

Then in another terminal:
```powershell
python kafka_producer.py ./sample_papers/
```

## 🎯 Expected Output

When processing a paper:

```
✓ Processed: research_paper.pdf
  Title: Deep Learning for Computer Vision
  Category: Deep Learning (confidence: 0.89)
  Saved to: ./classified_papers/Deep Learning/Deep_Learning_for_Computer_Vision_research_paper.pdf
```

## 🐛 Common Issues

**Issue: Kafka connection refused**
- Solution: Make sure Kafka and Zookeeper are running

**Issue: Groq API error**
- Solution: Check your API key in `.env` file
- Get free API key from https://console.groq.com

**Issue: Module not found**
- Solution: Run `pip install -r requirements.txt`

**Issue: Java not found (Spark)**
- Solution: Install Java 8 or 11 and set JAVA_HOME

## 📚 Next Steps

1. Add your PDF papers to a folder
2. Run the producer to submit them
3. Watch them get classified automatically!
4. Check the `classified_papers/` folder for results

## 💡 Tips

- The system works in real-time - papers are classified as they arrive
- You can submit papers while the system is running
- Press Ctrl+C to stop the streaming consumer
- Check logs for detailed processing information

---

**Need help?** Check the main README.md for detailed documentation.
