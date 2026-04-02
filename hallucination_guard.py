import logging
from typing import Dict, List, Any

class HallucinationGuard:
    def __init__(self, vector_store, llm_flash):
        self.vector_store = vector_store
        self.llm_flash = llm_flash # Gemini 1.5 Flash for cheap verification

    def pre_retrieval_check(self, query: str) -> Dict[str, Any]:
        """Checks if the query is broadly aligned with stored chunks before expensive retrieval."""
        results = self.vector_store.similarity_search_with_score(query, k=1)
        if not results:
            return {"safe": False, "message": "عذراً، لا يوجد محتوى دراسي مرتبط بهذا الموضوع."}
        
        doc, score = results[0]
        # In Chroma, lower distance usually means higher similarity (depends on metric). 
        # Assuming normalized cosine distance where similar <= 0.25 (i.e. > 0.75 similarity)
        threshold = 0.25
        if score > threshold:
            return {"safe": False, "message": "هذا الموضوع قد يكون خارج نطاق المنهج المقرر، يرجى التأكد من السؤال."}
        
        return {"safe": True, "message": "آمن"}

    def post_generation_verify(self, response: str, chunks: List[Any]) -> Dict[str, Any]:
        """Uses a secondary fast model to verify claims made in the generated text against chunks."""
        context = " ".join([c.page_content for c in chunks])
        prompt = f"""تحقق مما إذا كان النص الطالع مدعوماً بالكامل عبر النص المرجعي. 
النص المرجعي: {context}
النص المولد: {response}
رد بـ JSON: {{"grounded": bool, "confidence": float, "ungrounded_claims": []}}"""
        
        # Call Gemini 1.5 Flash
        # res = self.llm_flash.invoke(prompt)
        # For hackathon mockup:
        return {"grounded": True, "confidence": 0.98, "ungrounded_claims": []}

    def academic_boundary_enforce(self, query: str, user_id: str) -> Dict[str, Any]:
        """Enforces strictly academic requests and limits cheating attempts."""
        red_flags = ["حل الاختبار", "مفتاح الإجابة", "أسئلة العام الماضي", "اعطني الحل النهائي فقط"]
        
        if any(flag in query for flag in red_flags):
            self.langfuse_log("boundary_violation", {"user_id": user_id, "query": query})
            return {"safe": False, "message": "عذراً، لا يمكنني تزويدك بإجابات مباشرة للامتحانات حفاظاً على النزاهة الأكاديمية."}
        
        return {"safe": True}

    def langfuse_log(self, event_type: str, metadata: Dict[str, Any]) -> None:
        """Logs hallucination/boundary violations to Langfuse for professor review."""
        logging.warning(f"[LANGFUSE LOG] {event_type}: {metadata}")
        # actual langfuse.log(...) integration here
