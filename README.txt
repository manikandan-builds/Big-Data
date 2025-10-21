========================================
JOURNAL PAPER CLASSIFIER
Spark + RAG + Groq AI
========================================

QUICK START:
------------

1. Add your Groq API key to .env file:
   GROQ_API_KEY=gsk_your_key_here
   (Get free key from: https://console.groq.com)

2. Install dependencies:
   pip install -r requirements.txt

3. Add PDF files to input_papers folder

4. Run the processor:
   python process_papers.py

   OR watch mode (auto-process new files):
   python process_papers.py --watch


ESSENTIAL FILES:
----------------
- process_papers.py     : Main processor (batch or watch mode)
- paper_classifier.py   : RAG classifier with Groq
- config.py             : Configuration settings
- requirements.txt      : Python dependencies
- .env                  : Your API keys


FOLDERS:
--------
- input_papers/         : Drop PDF files here
- classified_papers/    : Results organized by category
  ├── Machine Learning/
  ├── Deep Learning/
  ├── Cloud Computing/
  ├── IOT/
  └── Big Data/


USAGE:
------

Batch Mode (process all at once):
  python process_papers.py

Watch Mode (auto-process new files):
  python process_papers.py --watch

Copy papers from another location:
  copy "C:\path\to\papers\*.pdf" input_papers\


CATEGORIES:
-----------
Papers are automatically classified into:
- Machine Learning
- Deep Learning
- Cloud Computing
- IOT (Internet of Things)
- Big Data


REQUIREMENTS:
-------------
- Python 3.8+
- Java 8 or 11 (for Spark)
- Groq API key (free at console.groq.com)


TROUBLESHOOTING:
----------------
- No PDFs found: Add .pdf files to input_papers folder
- Groq API error: Check API key in .env file
- Module error: Run "pip install -r requirements.txt"


========================================
Simple. Fast. Powered by Groq AI.
========================================
