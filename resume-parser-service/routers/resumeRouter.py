from fastapi import APIRouter
from typing import Annotated
from pypdf import PdfReader 
from io import BytesIO
import re
import spacy
import spacy_ngram
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from fastapi import FastAPI,File,UploadFile,Form

nlp=spacy.load("en_core_web_sm")
nlp.add_pipe('spacy-ngram')

skill_list=pd.read_csv('skills.csv')
skill_list["Skill"]=skill_list["Skill"].str.strip()
skills_db=skill_list.values.tolist()
skills_db=[skill[0].lower() for skill in skills_db]


resumeRouter=APIRouter()


@resumeRouter.get("/")
def getHome():
    return {"message" : " Hello Prabhu!"}
@resumeRouter.post('/parse-resume')
async def parse_resume(
    file:UploadFile=File(...),
    job_desc:str=Form(...),
    ):
    
   contents=await file.read()
   pdf_file=BytesIO(contents)
   reader=PdfReader(pdf_file)
   page=reader.pages[0];
   content=page.extract_text()
   phone=re.findall(r'\+[0-9]+-[0-9]+',content);
   gmail=re.findall(r'[a-z0-9A-Z\.\-+_]+@[a-z0-9\.\-+_]+\.[a-z]+',content)
   skills=extract_skills(content)
   similarity=calculate_similarity(content,job_desc);
   return {
        "filename" : file.filename,
        "Phone":phone,
        "Email":gmail,
        "Skills" : skills,
        "Similarity": similarity
    }
def calculate_similarity(resume_text,job_desc):
    resume_clean=text_cleaner(resume_text)
    job_desc_clean=text_cleaner(job_desc)
    vector=TfidfVectorizer()
    docs=[resume_clean,job_desc_clean]
    transformed_output=vector.fit_transform(docs)
    similarity=cosine_similarity(transformed_output[0],transformed_output[1])
    return similarity[0][0]
    
    
def text_cleaner(text):
    doc=nlp(text)
    custom_stopwords={'\n','♂','+'}
    nlp.Defaults.stop_words.update(custom_stopwords)
    for word in custom_stopwords:
         nlp.vocab[word].is_stop=True

    normalized_tokens=[token.lemma_.lower() for token in doc
                    if not token.is_stop and not token.is_punct]
    text_new=" ".join(normalized_tokens)
    doc_new=nlp(text_new)

    bigrams = [bigram.replace("_", " ") for bigram in doc_new._.ngram_2]
    normalized_tokens.extend(bigrams)
    final_text=" ".join(normalized_tokens)
    return final_text    
    
def extract_skills(content):

    doc=nlp(content)
    custom_stopwords={'\n','♂','+'}
    nlp.Defaults.stop_words.update(custom_stopwords)
    for word in custom_stopwords:
         nlp.vocab[word].is_stop=True

    normalized_tokens=[token.lemma_.lower() for token in doc
                    if not token.is_stop and not token.is_punct]
    text_new=" ".join(normalized_tokens)
    doc_new=nlp(text_new)

    bigrams = [bigram.replace("_", " ") for bigram in doc_new._.ngram_2]
    normalized_tokens.extend(bigrams)
    
 
    skills_add=["node.js","python","java","c++","sql","javascript","react","angular","aws","azure","docker","kubernetes","git","linux","html","css","django","flask","spring","hibernate","tensorflow","pytorch","scikit-learn","express.js","vue.js","ruby on rails","php","swift","objective-c","go","rust","scala","perl","typescript","flutter","react native","xamarin","cordova"];
    skills_db.extend(skills_add)
    extracted_skills=set()
    for token in normalized_tokens:
        token=token.lower()
        if token in skills_db:
            extracted_skills.add(token);
    
    
    return extracted_skills



