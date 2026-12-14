from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from youtube_transcript_api._errors import TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from pathlib import Path

# Step 1-A - Indexing (Document Ingestion)

video_id = "Gfr50f6ZBvo" # only the ID, not full URL
try:
    # If you don’t care which language, this returns the “best” one
    ytt = YouTubeTranscriptApi()
    fetched = ytt.fetch(video_id, languages= ["en"])

    transcript_list = fetched.to_raw_data()

    # Flatten it to plane text
    transcript = " ".join(chunk["text"] for chunk in transcript_list)
    #print(transcript)

except TranscriptsDisabled:
    print("No captions available for this video.")
except Exception as e:
    print(f"Error: {e}")

# Step 1-B- Indexing (Text Splitting)

splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
chunks = splitter.create_documents([transcript])
print(len(chunks))

# Step 1-C & D- Indexing (Embedding Generation and Storing in Vector Store)

embeddings = OpenAIEmbeddings(model = "text-embedding-3-small")

faiss_path = f"vectorstore/{video_id}"

if Path(faiss_path).exists():
    vector_store = FAISS.load_local(
        faiss_path,
        embeddings,
        allow_dangerous_deserialization=True
    )
    print("Existing vector store loaded.")
else:
    vector_store = FAISS.from_documents(chunks, embeddings)
    vector_store.save_local(faiss_path)
    print("New vector store created and saved.")
    
print(vector_store.index_to_docstore_id)
print(vector_store.get_by_ids('2436bdb8-3f5f-49c6-8915-0c654c888700'))


# Step 2 - Retrieval    

retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})
print(f"VectorStoreRetriever {retriever}")

# Step 3 - Augmentation

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
prompt = PromptTemplate(
    template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}
    """,
    input_variables = ['context', 'question']
)

question          = "is the topic of nuclear fusion discussed in this video? if yes then what was discussed"
retrieved_docs    = retriever.invoke(question)
context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
final_prompt = prompt.invoke({"context": context_text, "question": question})

# Step 4 - Generation
answer = llm.invoke(final_prompt)
print(answer.content)

#************************************ Building a Chain **********************************#
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

def format_docs(retrieved_docs):
  context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
  return context_text

parallel_chain = RunnableParallel({
    'context': retriever | RunnableLambda(format_docs),
    'question': RunnablePassthrough()
})
parallel_chain.invoke('who is Demis')

parser = StrOutputParser()
main_chain = parallel_chain | prompt | llm | parser
summary = main_chain.invoke('Can you summarize the video')
print(summary)