# NLP Practical Exam – Set B
### Airline Sentiment Analysis Using Natural Language Processing

## Project Overview

This project focuses on analyzing airline customer feedback using Natural Language Processing (NLP) and Machine Learning techniques.

The project uses the Twitter US Airline Sentiment dataset to classify customer tweets into three sentiment categories:

- **Negative**
- **Neutral**
- **Positive**

It explores text preprocessing, feature extraction, Word2Vec embeddings, sentiment classification, POS tagging, and a Streamlit web application.

## Dataset

**Dataset:** Twitter US Airline Sentiment (`Tweets.csv`)

The dataset contains 14,640 tweets related to different US airlines.

Important columns used:

- `airline` – Airline name
- `airline_sentiment` – Sentiment label
- `negativereason` – Reason for negative feedback
- `text` – Original tweet

## Technologies & Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- Gensim
- TextBlob
- Streamlit
- Joblib

## Project Workflow

### Step 1: NLP Fundamentals and Text Preprocessing
- Explored the dataset and sentiment distribution.
- Performed text analysis and visualization.
- Used Regular Expressions for text cleaning.
- Applied tokenization, stopword removal, and lemmatization.
- Compared stemming and lemmatization.
- Identified the most frequent words.

### Step 2: Text Representation
- Implemented Bag of Words (BoW).
- Implemented TF-IDF.
- Explored unigram and bigram features.
- Applied vectorization to the complete dataset.

### Step 3: Word Embeddings
- Implemented Word2Vec using CBOW.
- Implemented Word2Vec using Skip-gram.
- Explored word similarities.
- Compared embedding similarities.
- Visualized word embeddings using PCA.

### Step 4: Sentiment Classification
Implemented and evaluated:

1. Always-Negative Baseline
2. Bag of Words + Logistic Regression
3. TF-IDF + Logistic Regression
4. TF-IDF N-gram + Logistic Regression
5. Averaged Word2Vec + Logistic Regression

The models were evaluated using accuracy, precision, recall, F1-score, and confusion matrices.

### Step 5: Sentiment Analysis Comparison and POS Tagging
- Implemented Rule-Based Sentiment Analysis.
- Implemented TextBlob Sentiment Analysis.
- Compared Rule-Based, TextBlob, and Machine Learning approaches.
- Applied POS tagging to sample tweets.
- Extracted frequent nouns from negative tweets.
- Compared extracted nouns with negative feedback categories.

### Step 6: Streamlit Application
Developed a web application that allows users to:
- Enter an airline-related tweet.
- Analyze its sentiment.
- View the predicted sentiment category.

The application uses the saved TF-IDF N-gram and Logistic Regression pipeline.

### Step 7: Evaluation and Documentation
- Compared model performance.
- Documented observations and limitations.
- Prepared project documentation.

## Model Performance

### Classification Models

| Model | Accuracy |
|---|---:|
| Always-Negative Baseline | 62.67% |
| BoW + Logistic Regression | 75.31% |
| TF-IDF + Logistic Regression | 75.07% |
| TF-IDF N-gram + Logistic Regression | **76.78%** |
| Averaged Word2Vec + Logistic Regression | 68.51% |

**Best Model:** TF-IDF N-gram + Logistic Regression

- Accuracy: 76.78%
- Macro F1-score: 0.72

### Sentiment Approach Comparison

Evaluated on the same 1,000 test tweets:

| Method | Accuracy |
|---|---:|
| Rule-Based | 44.40% |
| TextBlob | 46.80% |
| Machine Learning | **78.10%** |

The Machine Learning approach performed better than the Rule-Based and TextBlob approaches.

## Project Structure

```text
nlp/
│
├── NLP_Practical_Exam_SetB.ipynb
├── Tweets.csv
├── sentiment_pipeline.pkl
├── app.py
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd nlp-practical-exam-set-b
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `NLP_Practical_Exam_SetB.ipynb` to explore the complete NLP workflow.

### 6. Run the Streamlit Application

Make sure `app.py` and `sentiment_pipeline.pkl` are in the same directory.

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## Key Findings

- Negative tweets represent the largest sentiment category in the dataset.
- TF-IDF N-gram performed better than the other tested classification models.
- Averaged Word2Vec performed less effectively than sparse text representations for this classification task.
- Rule-Based and TextBlob approaches struggled compared with the trained Machine Learning model.
- Frequent nouns in negative tweets highlighted recurring customer complaints involving flights, baggage, and customer service.

## Conclusion

This project demonstrates the complete NLP workflow, from raw text preprocessing to sentiment classification and application development.

By experimenting with multiple text representation techniques and classification approaches, TF-IDF N-gram with Logistic Regression achieved the best classification performance among the tested models.

The Streamlit application makes the trained model accessible through a simple user interface for analyzing airline customer feedback.

---

**Project:** NLP Practical Exam – Set B  
**Domain:** Natural Language Processing and Machine Learning  
**Language:** Python
