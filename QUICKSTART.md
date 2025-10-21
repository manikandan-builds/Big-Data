# Quick Start Guide

Get the Journal Paper Classifier running in 3 minutes!

**No Kafka needed - just Spark Streaming + file monitoring!**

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

### 3. Start the Classifier

**Terminal 1 - Start Spark Streaming:**
```powershell
python spark_streaming_consumer.py
```

### 4. Submit Papers (Choose any method)

**Method 1: Using script**
```powershell
# Single paper
python submit_papers.py path/to/paper.pdf

# All papers in a folder
python submit_papers.py path/to/papers/
```

**Method 2: Copy files**
```powershell
copy path\to\*.pdf input_papers\
```

**Method 3: Drag & Drop**
- Just drag PDF files into `input_papers` folder!

## 📊 Check Results

Papers will be organized in `classified_papers/` folder:

```
classified_papers/
├── Machine Learning/
├── Cloud Computing/
├── IOT/
└── Big Data/

## 🧰 Test the Classifier

Test without Spark Streaming:

```powershell
python test_classifier.py
```

### Windows Batch Script

**Start the system:**
```powershell
start_system.bat
```

## ⚡ One-Command Start

```powershell
python spark_streaming_consumer.py
```

Then drop PDF files into `input_papers` folder!

## 🎯 Expected Output

When processing a paper:

```
✓ Processed: research_paper.pdf
  Title: Deep Learning for Computer Vision
  Category: Deep Learning (confidence: 0.89)
  Saved to: ./classified_papers/Deep Learning/Deep_Learning_for_Computer_Vision_research_paper.pdf
```

## 🐛 Common Issues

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
