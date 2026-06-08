from flask import *
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import spacy

nlp = spacy.load("en_core_web_lg")

def clean_function(text):
    text = text.lower()
    text = nlp(text)
    text = [t for t in text]
    text = [t for t in text if not t.is_punct]
    text = [t for t in text if not t.is_stop]
    text = [t.lemma_ for t in text]
    text = " ".join(text)
    return text

def extract_keywords(text):
    doc = nlp(text)
    keywords = []
    for token in doc:
        if token.is_stop == False and token.is_punct == False:
            if token.pos_ in ["NOUN", "PROPN", "ADJ"]:
                keywords.append(token.lemma_.lower())
    return list(set(keywords))

app = Flask(__name__)

def extract_text_pdf(pdf):
    reader = PdfReader(pdf)
    text = ""
    for page in reader.pages:
        text = text + page.extract_text()
    return text

@app.route("/",methods=["GET","POST"])
def home():
    if request.method == "POST":
        resume_pdf = request.files.get("resume_pdf")
        jd_pdf = request.files.get("jd_pdf")
        
        resume_text = extract_text_pdf(resume_pdf)
        jd_text = extract_text_pdf(jd_pdf)
        
        clean_resume = clean_function(resume_text)
        clean_jd = clean_function(jd_text)
        
        resume_keywords = extract_keywords(resume_text)
        jd_keywords = extract_keywords(jd_text)
        
        matched_skills = list(set(resume_keywords) & set(jd_keywords))
        missing_skills = list(set(jd_keywords) - set(resume_keywords))
        
        suggestions = []
        for skill in missing_skills:
            suggestions.append(f"Add {skill} related skills or projects to improve ATS score")
        suggestions = suggestions[:5]
        
        tv = TfidfVectorizer()
        vectors = tv.fit_transform([clean_resume,clean_jd])
        score = cosine_similarity(vectors[0],vectors[1])
        score = score[0][0] * 100
        msg = f"Your Score is {score:.2f}%"
        return render_template(
            "home.html",
            msg=msg,
            matched_skills=matched_skills[:10],
            missing_skills=missing_skills[:10],
            suggestions=suggestions
        )
    else:
        return render_template("home.html")
    
if __name__ == "__main__":
    app.run(debug=True,use_reloader=True)