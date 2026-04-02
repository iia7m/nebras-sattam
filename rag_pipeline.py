import hashlib
from typing import List, Dict, Any, AsyncGenerator
import fitz  # PyMuPDF
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class DocumentIngestionService:
    def __init__(self, vector_store_dir: str = "./chroma_db"):
        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
        self.vector_store = Chroma(
            collection_name="psau_curriculum",
            embedding_function=self.embeddings,
            persist_directory=vector_store_dir
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=512,
            chunk_overlap=64,
            separators=["\n\n", "\n", ".", "؛", " ", ""]
        )

    def generate_chunk_hash(self, text: str) -> str:
        """Generates SHA256 hash for deduplication."""
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    async def ingest_document(self, file_path: str, course_code: str, chapter: str) -> Dict[str, Any]:
        """Ingests a PDF/PPTX using PyMuPDF (excellent for RTL Arabic), chunks semantically, and upserts to ChromaDB."""
        try:
            loader = PyMuPDFLoader(file_path)
            docs = await loader.aload()
            for doc in docs:
                doc.metadata.update({"course_code": course_code, "chapter": chapter, "source_file": file_path.split("/")[-1]})
            
            chunks = self.text_splitter.split_documents(docs)
            new_chunks, ids = [], []
            for chunk in chunks:
                chunk_id = self.generate_chunk_hash(chunk.page_content)
                if not self.vector_store.get(ids=[chunk_id])["ids"]:
                    new_chunks.append(chunk)
                    ids.append(chunk_id)

            if new_chunks:
                self.vector_store.add_documents(documents=new_chunks, ids=ids)
            return {"status": "success", "chunks_added": len(new_chunks)}

        except Exception as e:
            return {"status": "error", "message": str(e)}

class RAGRetrievalChain:
    def __init__(self, vector_store_dir: str = "./chroma_db"):
        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
        self.vector_store = Chroma(
            collection_name="psau_curriculum",
            embedding_function=self.embeddings,
            persist_directory=vector_store_dir
        )
        self.retriever = self.vector_store.as_retriever(
            search_type="mmr", search_kwargs={"k": 5, "fetch_k": 20} 
        )
        self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0.2, streaming=True)
    
    def _format_docs(self, docs) -> str:
        return "\n\n".join(f"[الفصل: {d.metadata.get('chapter', 'غير محدد')}]\n{d.page_content}" for d in docs)

    async def stream_rag_response(self, query: str, course_code: str) -> AsyncGenerator[str, None]:
        """LCEL Chain with Streaming support."""
        system_template = """أنت "نبراس سطام"، مساعد أكاديمي ذكي مخصص لطلاب الهندسة في جامعة الأمير سطام بن عبدالعزيز. اعتمد فقط على المحتوى الأكاديمي التالي للإجابة:\n{context}\nإذا كان السؤال خارج النطاق، اعتذر بلطف."""
        prompt = ChatPromptTemplate.from_messages([("system", system_template), ("human", "{question}")])
        rag_chain = ({"context": self.retriever | self._format_docs, "question": RunnablePassthrough()} | prompt | self.llm | StrOutputParser())
        async for chunk in rag_chain.astream(query):
            yield chunk
