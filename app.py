from flask import Flask, request, jsonify, render_template
import os
import requests

print("🚀 Help desk...")


# ----------------------------
# LangChain Imports
# ----------------------------

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain_community.llms import HuggingFacePipeline

from transformers import pipeline


#---------------------------
#Flask App
#---------------------------
app=Flask(__name__)

#---------------------------
#load Multiple pdfs
#--------------------------
documents=[]

pdf_folder="uploads"

for file in os.listdir(pdf_folder):
  if file.endswith(".pdf"):
    pdf_path=os.path.join(pdf_folder,file)

    loader=PyPDFLoader(pdf_path)
    docs=loader.load()#read and store in docs

    documents.extend(docs)

#---------------------------
#text splitter
#--------------------------
text_splitter=RecursiveCharacterTextSplitter(
  chunk_size=500,
  chunk_overlap=100
)

docs=text_splitter.split_documents(documents)

#---------------------------
#embedding
#--------------------------

embedding=HuggingFaceEmbeddings(
  model_name="sentence-transformers/all-MiniLM-L6-v2"
)

#----------------------
#Vector Database
#----------------------

vectorstore=Chroma.from_documents(
  docs,
  embedding
)

#-----------------------
#Retriever
#------------------------
retriever=vectorstore.as_retriever(
  search_kwargs={"k":4}
)

#----------------------
#Load LLM
#-----------------------

generator=pipeline(
  "text2text-generation",
  model="google/flan-t5-base",
  max_length=150
)
llm=HuggingFacePipeline(
  pipeline=generator
)

#------------------------
#Create QA System
#-------------------------

qa=RetrievalQA.from_chain_type(
  llm=llm,
  retriever=retriever,
  chain_type="stuff",
  return_source_documents=True
)


#-----------------------------
#Home Route
#-----------------------------

@app.route("/")
def home():
  return render_template("index.html")

#-----------------------------
#Ask Route
#-----------------------------


@app.route("/ask",methods=["POST"]) # most secure data data will pass in securly(post)
def ask():
  data=request.get_json()

  if not data or "question" not in data:
    return jsonify({
      "answer":"Please send a question"
    }),400   # 400 means bad request 

  question=data["question"].lower().strip()

  #greetings
  if question in ["hai","hello","hey"]:
    return jsonify({
      "answer":"Hello! 👋 Welcome to GenAI Academic Helpdesk."
    })

  #Thank You
  if "thank" in question:
    return jsonify({
      "answer":"You're Welcome 😊"
    })

  if "bye" in question:
    return jsonify({
      "answer":"Goodbye 👋 Have a great day!"
    })

  #AI Query
  try:
    result=qa.invoke({
      "query":question
    })

    answer=result["result"]
    doc=result["source_documents"][0]

   # os.path used ti remove foldername and it gives only filename
    source=os.path.basename(
      doc.metadata["source"]
    )

    page=doc.metadata.get("page",0)

    return jsonify({
      "answer":answer,
      "source":source,
      "page":page
    })
  except Exception as e:
    return jsonify({
      "answer":"Sorry, something went wrong."
    })

#------------------------
#Run Server
#------------------------

if __name__=="__main__":
  app.run(debug=True)







