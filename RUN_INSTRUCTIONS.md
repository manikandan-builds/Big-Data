# 🚀 How to Run - Simple Instructions

## ✅ System Updated: Kafka Removed!

Your system now uses **Spark Streaming with file monitoring** - much simpler!

---

## 📋 Prerequisites Check

✅ Python 3.8+ installed  
✅ Java 8 or 11 installed (for Spark)  
✅ Dependencies installed: `pip install -r requirements.txt`  
✅ Groq API key added to `.env` file  

---

## 🎯 Running the System (2 Steps)

### **Step 1: Start Spark Streaming**

Open a terminal and run:

```powershell
python spark_streaming_consumer.py
```

**You should see:**
```
============================================================
Spark Streaming Paper Classifier Started
============================================================
Input Directory: ./input_papers
Output Directory: ./classified_papers
Categories: Machine Learning, Deep Learning, Cloud Computing, IOT, Big Data
============================================================

🚀 Streaming started! Monitoring: ./input_papers
Drop PDF files into the input directory to process them.
Press Ctrl+C to stop
```

✅ **Leave this running!** It will monitor for new PDF files.

---

### **Step 2: Add PDF Files**

Choose **any** of these methods:

#### **Method A: Use the submission script** (Recommended)

```powershell
# Submit a single PDF
python submit_papers.py path\to\your\paper.pdf

# Submit all PDFs from a folder
python submit_papers.py C:\Users\YourName\Documents\research_papers\
```

#### **Method B: Copy files manually**

```powershell
copy C:\path\to\your\papers\*.pdf input_papers\
```

#### **Method C: Drag and drop**

1. Open the `input_papers` folder
2. Drag your PDF files into it
3. Done!

---

## 📊 What Happens Next

1. **Spark detects** the new PDF file(s)
2. **Extracts** text and title using AI
3. **Classifies** using Groq LLM
4. **Organizes** into category folders

**Console output:**
```
Detected new file: research_paper.pdf

✓ Processed: research_paper.pdf
  Title: Deep Learning for Computer Vision Applications
  Category: Deep Learning (confidence: 0.92)
  Saved to: ./classified_papers/Deep Learning/Deep_Learning_for_Computer_Vision_research_paper.pdf
```

---

## 📁 Check Your Results

Papers are automatically organized:

```
classified_papers/
├── Machine Learning/
├── Deep Learning/
├── Cloud Computing/
├── IOT/
└── Big Data/
```

---

## 🛑 To Stop

Press **Ctrl+C** in the terminal running Spark Streaming.

---

## 🔄 Complete Example

**Terminal 1:**
```powershell
# Start the system
python spark_streaming_consumer.py
```

**Terminal 2 (or File Explorer):**
```powershell
# Submit papers
python submit_papers.py C:\Downloads\research_papers\

# OR just copy files
copy C:\Downloads\*.pdf input_papers\

# OR drag and drop into input_papers folder
```

**That's it!** Papers are processed automatically.

---

## ⚡ Quick Commands Reference

| Action | Command |
|--------|---------|
| **Start system** | `python spark_streaming_consumer.py` |
| **Submit single paper** | `python submit_papers.py paper.pdf` |
| **Submit folder** | `python submit_papers.py folder_path\` |
| **Test classifier** | `python test_classifier.py` |
| **Stop system** | Press `Ctrl+C` |

---

## 💡 Key Differences from Kafka Version

| Before (Kafka) | Now (File-based) |
|----------------|------------------|
| ❌ Need Zookeeper | ✅ Not needed |
| ❌ Need Kafka server | ✅ Not needed |
| ❌ Create topics | ✅ Not needed |
| ❌ kafka_producer.py | ✅ submit_papers.py (simpler) |
| ❌ Complex setup | ✅ Just run one script |
| ❌ 5+ terminals | ✅ 1 terminal |

---

## 🎓 Folders Explained

| Folder | Purpose |
|--------|---------|
| `input_papers/` | **Drop PDF files here** - Spark monitors this |
| `classified_papers/` | **Results appear here** - organized by category |
| `checkpoint/` | Spark's internal state (auto-created) |

---

## 🐛 Common Issues

**Issue: "No module named 'pyspark'"**
```powershell
pip install -r requirements.txt
```

**Issue: "Java not found"**
- Install Java 8 or 11
- Set JAVA_HOME environment variable

**Issue: "Groq API error"**
- Check your API key in `.env` file
- Get free key from https://console.groq.com

**Issue: "Files not being processed"**
- Ensure Spark Streaming is running
- Check files are in `input_papers` folder
- Verify files have `.pdf` extension

---

## ✨ Features

✅ **Real-time processing** - Files processed as they arrive  
✅ **No Kafka needed** - Simple file-based streaming  
✅ **Automatic classification** - AI-powered categorization  
✅ **Multiple input methods** - Script, copy, or drag-drop  
✅ **Organized output** - Papers sorted by category  
✅ **Fast processing** - Groq's ultra-fast LLM  

---

## 📚 Need More Help?

- **Quick start**: See `QUICKSTART.md`
- **Detailed guide**: See `README.md`
- **Usage examples**: See `USAGE_GUIDE.md`
- **Groq API setup**: See `.env` file

---

**Happy classifying! 📚🤖**
