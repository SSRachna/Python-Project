import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text(text):
    text = text.replace("\r", "\n")
    text = re.sub(r"\n+", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"[^A-Za-z0-9?\n.,:()\- ]+", "", text)
    return text.lower().strip()


def split_into_questions(text):
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    questions = []
    current = []

    for line in lines:
        # Skip headings like "question paper 1"
        if re.match(r"^question\s+paper\s+\d+$", line.lower()):
            continue

        if re.match(r"^(q\.?\s*\d+|\d+[.)])", line.lower()):
            if current:
                questions.append(" ".join(current).strip())
                current = []
        current.append(line)

    if current:
        questions.append(" ".join(current).strip())

    cleaned_questions = []
    for q in questions:
        q = re.sub(r"\s+", " ", q).strip(" .,-:")
        if len(q) >= 15 and not re.match(r"^question\s+paper\s+\d+$", q):
            cleaned_questions.append(q)

    return cleaned_questions


def predict_repeated_questions(papers_text, similarity_threshold=0.30):
    paper_questions = []

    for paper_text in papers_text:
        cleaned = clean_text(paper_text)
        questions = split_into_questions(cleaned)
        paper_questions.append(questions)

    flat_questions = []
    paper_ids = []

    for i, questions in enumerate(paper_questions):
        for q in questions:
            flat_questions.append(q)
            paper_ids.append(i)

    if len(flat_questions) < 2:
        return ["Not enough questions found to compare."]

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectors = vectorizer.fit_transform(flat_questions)
    similarity_matrix = cosine_similarity(vectors)

    repeated = []
    seen = set()

    for i in range(len(flat_questions)):
        for j in range(i + 1, len(flat_questions)):
            if paper_ids[i] == paper_ids[j]:
                continue

            if similarity_matrix[i][j] >= similarity_threshold:
                if flat_questions[i] not in seen:
                    repeated.append(flat_questions[i])
                    seen.add(flat_questions[i])
                if flat_questions[j] not in seen:
                    repeated.append(flat_questions[j])
                    seen.add(flat_questions[j])

    return repeated if repeated else ["No significant repeated questions found."]
