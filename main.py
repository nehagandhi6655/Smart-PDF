from pypdf import PdfReader
from langchain_community.embeddings import HuggingFaceEmbeddings
from pypdf import PdfReader
reader = PdfReader("sample.pdf")
text=""
for page in reader.pages:
    text+=page.extract_text()
print(text[:1000])
def split_text(text,size=300):
    words=text.split()
    chunks=[]

    for i in range(0,len(words),size):
        chunk="".join(words[i:i+size])
        chunks.append(chunk)
    return chunks
chunks=split_text(text)
print("Total chunks:",len(chunks))
embeddings= HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectors=embeddings.embed_documents(chunks)
print("Embeddings created")
from langchain_community.vectorstores import Chroma

db = Chroma.from_texts(chunks, embeddings)
print("Database created")
retriever=db.as_retriever()
while True:
    query = input("\nAsk a question about the PDF (type exit to quit): ")

    if query.lower() == "exit":
        break

    docs = retriever.invoke(query)

    print("\nMost relevant section from document:\n")
    print(docs[0].page_content[:500])