# AI-Based Question Paper Predictor

## 1. Project Overview

The **AI-Based Question Paper Predictor** is a Python-based application designed to analyze previous examination question papers and identify potentially repeated questions.

The application allows users to upload multiple PDF question papers. It extracts text from the uploaded documents, processes and organizes the questions, and applies Natural Language Processing (NLP) techniques to identify similar questions across different papers.

The system uses **TF-IDF Vectorization and Cosine Similarity** to compare questions and predict potentially repeated questions based on textual similarity.


**ARCHITECTURAL WORKFLOW**

<img width="864" height="1152" alt="ARCHITECTUAL WORKFLOW" src="https://github.com/user-attachments/assets/355e6c08-bfd6-42a6-8f90-efc3e88d3454" />



## 2. Objectives

- Automate the extraction of questions from PDF question papers.
- Identify frequently repeated or textually similar questions.
- Reduce the time required for manual analysis of previous question papers.
- Help students identify potentially important questions for examination preparation.
- Provide a simple interface for uploading and analyzing multiple question papers.

## 3. Key Features

- **Multiple PDF Upload:** Upload multiple question papers for analysis.
- **PDF Text Extraction:** Extract text from PDF documents using PyMuPDF.
- **Text Preprocessing:** Clean and normalize extracted text.
- **Question Identification:** Identify and organize questions using Python regular expressions.
- **TF-IDF Vectorization:** Convert textual questions into numerical feature vectors.
- **Cosine Similarity:** Compare questions and calculate their textual similarity.
- **Repeated Question Identification:** Identify similar questions across different question papers.
- **FastAPI Backend:** Handle file uploads and process question papers through API endpoints.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend application and API development |
| PyMuPDF | Extracting text from PDF documents |
| Scikit-learn | TF-IDF vectorization and similarity calculation |
| NumPy | Numerical computing dependency |
| Regular Expressions (re) | Text cleaning and question identification |
| HTML | User interface template |

## 5. System Workflow

1. The user uploads multiple PDF question papers.
2. FastAPI receives and validates the uploaded files.
3. The uploaded PDF files are saved in the uploads directory.
4. PyMuPDF extracts text from each PDF.
5. The extracted text is cleaned and normalized.
6. Questions are identified and separated using regular expressions.
7. TF-IDF Vectorization converts questions into numerical representations.
8. Cosine Similarity calculates the similarity between questions.
9. Questions from different papers are compared using a similarity threshold of 0.30.
10. The application returns potentially repeated questions and extracted question details.

## 6. Project Architecture

The application consists of the following major components:

- **User Interface:** Provides the interface for uploading question paper PDFs.
- **FastAPI Application:** Receives uploaded files and coordinates processing.
- **PDF Extraction Module:** Extracts text from PDF documents using PyMuPDF.
- **Text Processing Module:** Cleans the extracted text and identifies individual questions.
- **Similarity Analysis Module:** Applies TF-IDF and Cosine Similarity to identify similar questions.
- **Result Generation:** Returns the extracted questions and potentially repeated questions.

## 7. Project Structure

```text
AI-Question-Paper-Predictor/
│
├── app.py
├── extract_text.py
├── predict_questions.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── uploads/
```

## 8. Installation and Setup

### Prerequisites

- Python 3.9 or above
- pip package manager
- Git

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Question-Paper-Predictor
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
uvicorn app:app --reload
```

### Step 5: Access the Application

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

## 9. API Endpoint

### Home Page

- **Method:** GET
- **Endpoint:** `/`
- **Purpose:** Loads the application's HTML interface.

### Upload Question Papers

- **Method:** POST
- **Endpoint:** `/upload/`
- **Input:** Multiple PDF files.
- **Purpose:** Extracts questions, compares their textual similarity and returns the analysis results.

## 10. Algorithms and Techniques

### TF-IDF (Term Frequency–Inverse Document Frequency)

TF-IDF converts text into numerical vectors based on the importance of words within the collection of questions.

The implementation uses unigram and bigram features and removes English stop words.

### Cosine Similarity

Cosine Similarity measures the similarity between two question vectors.

The application uses a similarity threshold of **0.30** to identify potentially similar questions.

Questions belonging to the same paper are excluded from the cross-paper comparison.

## 11. Expected Output

The application returns:

- Names of uploaded PDF files.
- Extracted questions from each PDF.
- Number of questions identified in each paper.
- Potentially repeated or similar questions across different papers.

The extracted question list is limited to the first 20 questions per uploaded paper in the API response.

## 12. Conclusion

The AI-Based Question Paper Predictor demonstrates the application of Python, NLP techniques and machine learning libraries in automating the analysis of examination question papers.

By combining PDF text extraction, text preprocessing, TF-IDF vectorization and Cosine Similarity, the application helps identify potentially repeated questions and supports more efficient examination preparation.
