# System Workflow Guide

## Complete Workflow Visualization

### Step-by-Step Process

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: Paper Submission                                        │
│                                                                  │
│  User Action:                                                    │
│  $ python kafka_producer.py research_paper.pdf                  │
│                                                                  │
│  What Happens:                                                   │
│  • Producer reads PDF file path                                 │
│  • Creates JSON message with metadata                           │
│  • Sends to Kafka topic "journal-papers"                        │
│                                                                  │
│  Output:                                                         │
│  ✓ Sent: research_paper.pdf                                     │
│    Topic: journal-papers                                         │
│    Partition: 0                                                  │
│    Offset: 42                                                    │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Message Queuing (Kafka)                                 │
│                                                                  │
│  Kafka Topic: journal-papers                                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                      │
│  │Partition0│  │Partition1│  │Partition2│                      │
│  │ [msg1]   │  │ [msg3]   │  │ [msg5]   │                      │
│  │ [msg2]   │  │ [msg4]   │  │ [msg6]   │                      │
│  └──────────┘  └──────────┘  └──────────┘                      │
│                                                                  │
│  Features:                                                       │
│  • Persistent storage                                            │
│  • Parallel processing                                           │
│  • Fault tolerance                                               │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: Spark Streaming Consumption                             │
│                                                                  │
│  Spark Streaming Consumer:                                       │
│  • Reads from Kafka in micro-batches                            │
│  • Processes messages in parallel                                │
│  • Maintains checkpoint for fault recovery                       │
│                                                                  │
│  Batch Processing:                                               │
│  ============================================================    │
│  Processing Batch ID: 0                                          │
│  ============================================================    │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: PDF Text Extraction                                     │
│                                                                  │
│  Using PyPDF2:                                                   │
│  • Opens PDF file                                                │
│  • Extracts text from first 3 pages                             │
│  • Captures title, abstract, introduction                        │
│                                                                  │
│  Extracted Text:                                                 │
│  "Deep Learning Approaches for Computer Vision..."               │
│  "Abstract: This paper presents a novel CNN..."                  │
│  "1. Introduction: Neural networks have..."                      │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: Title Extraction (RAG - Part 1)                         │
│                                                                  │
│  Using Groq LLM:                                               │
│  Prompt: "Extract the title of this research paper..."          │
│                                                                  │
│  LLM Response:                                                   │
│  "Deep Learning Approaches for Computer Vision Applications"    │
│                                                                  │
│  Fallback (if no API):                                           │
│  • Uses first non-empty line from text                          │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: Text Embedding (RAG - Part 2)                           │
│                                                                  │
│  Using Sentence-Transformers:                                    │
│  Model: all-MiniLM-L6-v2                                         │
│                                                                  │
│  Input Text:                                                     │
│  "Title: Deep Learning... Abstract: This paper..."               │
│                                                                  │
│  Output:                                                         │
│  [0.234, -0.567, 0.891, ..., 0.123]  (384-dim vector)          │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 7: Similarity Search (RAG - Part 3)                        │
│                                                                  │
│  FAISS Vector Store:                                             │
│  Category Knowledge Base:                                        │
│                                                                  │
│  ┌─────────────────┐  Similarity                                │
│  │ Machine Learning│  Score: 0.45                                │
│  ├─────────────────┤                                             │
│  │ Deep Learning   │  Score: 0.89  ← Best Match!                │
│  ├─────────────────┤                                             │
│  │ Cloud Computing │  Score: 0.23                                │
│  ├─────────────────┤                                             │
│  │ IOT             │  Score: 0.15                                │
│  ├─────────────────┤                                             │
│  │ Big Data        │  Score: 0.31                                │
│  └─────────────────┘                                             │
│                                                                  │
│  Top 2 Candidates: Deep Learning, Machine Learning              │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 8: Final Classification (RAG - Part 4)                     │
│                                                                  │
│  Using Groq LLM:                                               │
│  Prompt: "Classify this paper into one category..."             │
│                                                                  │
│  Context:                                                        │
│  • Paper title                                                   │
│  • Paper content excerpt                                         │
│  • Available categories                                          │
│  • Top similar categories from vector search                    │
│                                                                  │
│  LLM Decision:                                                   │
│  Category: "Deep Learning"                                       │
│  Confidence: 0.92                                                │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 9: File Organization                                       │
│                                                                  │
│  Actions:                                                        │
│  1. Create safe filename from title                             │
│     "Deep_Learning_Approaches_for_Computer_Vision_..."           │
│                                                                  │
│  2. Determine destination folder                                │
│     ./classified_papers/Deep Learning/                           │
│                                                                  │
│  3. Copy file to destination                                    │
│     Source: /original/path/research_paper.pdf                   │
│     Dest: ./classified_papers/Deep Learning/Deep_Learning...pdf │
│                                                                  │
│  4. Handle duplicates (if exists)                               │
│     Add counter: Deep_Learning..._1.pdf                          │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ STEP 10: Result Logging                                         │
│                                                                  │
│  Console Output:                                                 │
│  ✓ Processed: research_paper.pdf                                │
│    Title: Deep Learning Approaches for Computer Vision...        │
│    Category: Deep Learning (confidence: 0.92)                    │
│    Saved to: ./classified_papers/Deep Learning/Deep_Lear...pdf  │
│                                                                  │
│  Batch Summary:                                                  │
│  ============================================================    │
│  Batch 0 Summary:                                                │
│    Total papers: 1                                               │
│    Deep Learning: 1                                              │
│  ============================================================    │
└─────────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│ FINAL RESULT: Organized Papers                                  │
│                                                                  │
│  classified_papers/                                              │
│  └── Deep Learning/                                              │
│      └── Deep_Learning_Approaches_for_Computer_Vision_...pdf    │
│                                                                  │
│  ✅ Paper successfully classified and organized!                │
└─────────────────────────────────────────────────────────────────┘
```

## Parallel Processing Example

When multiple papers are submitted:

```
Papers Submitted:
├── paper1.pdf (ML topic)
├── paper2.pdf (DL topic)
├── paper3.pdf (Cloud topic)
└── paper4.pdf (IoT topic)

        ↓ (sent to Kafka)

Kafka Partitions:
┌──────────┐  ┌──────────┐  ┌──────────┐
│Partition0│  │Partition1│  │Partition2│
│ paper1   │  │ paper2   │  │ paper3   │
│ paper4   │  │          │  │          │
└──────────┘  └──────────┘  └──────────┘

        ↓ (processed by Spark)

Spark Processing (Parallel):
Thread 1: paper1 → ML classification
Thread 2: paper2 → DL classification
Thread 3: paper3 → Cloud classification
Thread 4: paper4 → IoT classification

        ↓ (organized)

Output Folders:
classified_papers/
├── Machine Learning/
│   └── paper1.pdf
├── Deep Learning/
│   └── paper2.pdf
├── Cloud Computing/
│   └── paper3.pdf
└── IOT/
    └── paper4.pdf
```

## Error Handling Workflow

```
Paper Submitted
    ↓
┌───────────────┐
│ PDF Readable? │
└───────┬───────┘
        │
    No  │  Yes
        ↓
┌──────────────────┐
│ Log Error        │
│ Status: "error"  │
│ Continue...      │
└──────────────────┘
        │
        ↓
┌───────────────┐
│ Text Extract? │
└───────┬───────┘
        │
    No  │  Yes
        ↓
┌──────────────────┐
│ Fallback:        │
│ Use filename     │
└──────────────────┘
        │
        ↓
┌───────────────┐
│ Groq API?     │
└───────┬───────┘
        │
    No  │  Yes
        ↓
┌──────────────────┐
│ Fallback:        │
│ Keyword matching │
└──────────────────┘
        │
        ↓
    Success!
```

## Timing Breakdown

Typical processing time for one paper:

```
Total: ~3-5 seconds

┌────────────────────────────┬──────────┐
│ Step                       │ Time     │
├────────────────────────────┼──────────┤
│ Kafka message send         │ 10ms     │
│ Spark batch trigger        │ 100ms    │
│ PDF text extraction        │ 200ms    │
│ Title extraction (LLM)     │ 1000ms   │
│ Text embedding             │ 100ms    │
│ Vector similarity search   │ 50ms     │
│ Final classification (LLM) │ 1500ms   │
│ File copy operation        │ 50ms     │
│ Logging and cleanup        │ 10ms     │
└────────────────────────────┴──────────┘
```

## Data Persistence

```
Checkpoint Directory:
./checkpoint/
├── commits/
│   └── 0, 1, 2, ... (batch IDs)
├── offsets/
│   └── Kafka offset tracking
└── metadata

Output Directory:
./classified_papers/
├── Machine Learning/
├── Deep Learning/
├── Cloud Computing/
├── IOT/
└── Big Data/

Kafka Storage:
/kafka-logs/
└── journal-papers-0/
    └── 00000000000000000000.log
```

## Monitoring Points

Key points to monitor in the workflow:

1. **Producer**: Message send success rate
2. **Kafka**: Topic lag, partition balance
3. **Spark**: Batch processing time, failures
4. **Classifier**: Confidence scores, errors
5. **File System**: Disk space, write permissions

---

**This workflow ensures reliable, scalable, and intelligent paper classification!**
