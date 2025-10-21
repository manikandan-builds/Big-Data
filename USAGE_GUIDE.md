# Usage Guide - Simplified (No Kafka)

## 🎯 How It Works

The system now uses **Spark Streaming with file monitoring** - much simpler than Kafka!

```
1. You drop PDF files into input_papers/ folder
2. Spark Streaming detects new files automatically
3. RAG classifier processes each paper
4. Papers are organized into category folders
```

## 📁 Folder Structure

```
Big Data/
├── input_papers/          # DROP PDF FILES HERE
├── classified_papers/     # RESULTS APPEAR HERE
│   ├── Machine Learning/
│   ├── Deep Learning/
│   ├── Cloud Computing/
│   ├── IOT/
│   └── Big Data/
└── [other project files]
```

## 🚀 Quick Start Commands

### Step 1: Start Spark Streaming

```powershell
python spark_streaming_consumer.py
```

**Output:**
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

### Step 2: Submit Papers (3 Ways)

**Option A: Use the submission script**
```powershell
# Single file
python submit_papers.py C:\Users\Documents\paper.pdf

# Entire folder
python submit_papers.py C:\Users\Documents\research_papers\
```

**Option B: Copy files manually**
```powershell
copy C:\Users\Documents\*.pdf input_papers\
```

**Option C: Drag and drop**
- Open `input_papers` folder in File Explorer
- Drag PDF files into it
- Done!

### Step 3: Watch the Magic!

Spark Streaming will automatically:
1. Detect the new PDF file
2. Extract text and title
3. Classify using Groq AI
4. Move to appropriate category folder

**Console output:**
```
Detected new file: research_paper.pdf

✓ Processed: research_paper.pdf
  Title: Deep Learning Approaches for Computer Vision
  Category: Deep Learning (confidence: 0.92)
  Saved to: ./classified_papers/Deep Learning/Deep_Learning_Approaches_for_Computer_Vision_research_paper.pdf
```

## 📊 Check Results

Browse the `classified_papers` folder:

```
classified_papers/
├── Machine Learning/
│   └── Random_Forest_Classification_paper1.pdf
├── Deep Learning/
│   └── CNN_for_Image_Recognition_paper2.pdf
├── Cloud Computing/
│   └── Kubernetes_Deployment_paper3.pdf
├── IOT/
│   └── Smart_Sensors_Network_paper4.pdf
└── Big Data/
    └── Hadoop_MapReduce_Analysis_paper5.pdf
```

## ⚙️ Configuration

Edit `.env` file to customize:

```bash
# Groq API Key (Required)
GROQ_API_KEY=gsk_your_key_here

# Input folder (where you drop PDFs)
INPUT_DIR=./input_papers

# Output folder (where classified papers go)
OUTPUT_BASE_DIR=./classified_papers

# Spark settings
SPARK_MASTER=local[*]
```

## 🔄 Workflow Example

**Scenario: You have 10 research papers to classify**

1. **Start the system:**
   ```powershell
   python spark_streaming_consumer.py
   ```

2. **Submit all papers at once:**
   ```powershell
   python submit_papers.py C:\Downloads\research_papers\
   ```

3. **Watch the console:**
   ```
   Found 10 PDF files
   ==================================================
   ✓ Submitted: paper1.pdf
   ✓ Submitted: paper2.pdf
   ...
   ✓ Submitted: paper10.pdf
   ==================================================
   Successfully submitted 10/10 papers
   ```

4. **Spark processes them:**
   ```
   Processing Batch ID: 0
   ==================================================
   Detected new file: paper1.pdf
   ✓ Processed: paper1.pdf
     Title: Machine Learning for Predictive Analytics
     Category: Machine Learning (confidence: 0.88)
   
   Detected new file: paper2.pdf
   ✓ Processed: paper2.pdf
     Title: Deep Neural Networks for NLP
     Category: Deep Learning (confidence: 0.95)
   ...
   ```

5. **Check results:**
   - All papers are now organized by category!

## 🛑 Stop the System

Press **Ctrl+C** in the terminal running Spark Streaming.

```
Stopping stream...
Stream stopped successfully
```

## 💡 Tips

1. **Leave Spark Streaming running** - it will process files as you add them
2. **Add files anytime** - no need to restart
3. **Batch processing** - drop multiple files at once
4. **Original files safe** - papers are copied, not moved
5. **Check confidence scores** - higher is better (0.0 to 1.0)

## 🐛 Troubleshooting

**Files not being processed?**
- Check that Spark Streaming is running
- Verify files are in `input_papers` folder
- Check file extension is `.pdf`

**Classification seems wrong?**
- Check confidence score (low score = uncertain)
- Verify Groq API key is set correctly
- Paper might be multi-topic (system picks best match)

**Spark errors?**
- Ensure Java 8 or 11 is installed
- Check JAVA_HOME environment variable
- Try restarting Spark Streaming

## 📈 Performance

- **Processing speed**: 2-5 seconds per paper
- **Batch size**: Processes up to 10 files per batch
- **Concurrent**: Can handle multiple files simultaneously
- **Groq speed**: Ultra-fast LLM inference

## 🎓 Categories Explained

| Category | Keywords | Example Topics |
|----------|----------|----------------|
| **Machine Learning** | Classification, regression, SVM, random forest | Traditional ML algorithms |
| **Deep Learning** | Neural networks, CNN, RNN, transformers | Deep neural networks |
| **Cloud Computing** | AWS, Azure, Kubernetes, Docker | Cloud platforms & containers |
| **IOT** | Sensors, embedded systems, MQTT | Internet of Things |
| **Big Data** | Hadoop, Spark, MapReduce | Large-scale data processing |

---

**That's it! No Kafka, no complexity - just simple file-based streaming!** 🚀
