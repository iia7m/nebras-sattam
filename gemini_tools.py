import google.generativeai as genai
from typing import Dict, Any

analyze_curriculum_chunk = genai.types.FunctionDeclaration(
    name="analyze_curriculum_chunk",
    description="Extracts concepts, Bloom level, prerequisites, and misconceptions from a chunk. Run BEFORE any explanation or question generation.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "chunk_text": genai.types.Schema(type=genai.types.Type.STRING),
            "course_code": genai.types.Schema(type=genai.types.Type.STRING),
            "chapter": genai.types.Schema(type=genai.types.Type.STRING),
            "student_bloom_level": genai.types.Schema(type=genai.types.Type.STRING)
        },
        required=["chunk_text", "course_code"]
    )
)

generate_exam_questions = genai.types.FunctionDeclaration(
    name="generate_exam_questions",
    description="Generates exam questions matching professor's style, one Bloom level above student current mastery.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "topic": genai.types.Schema(type=genai.types.Type.STRING),
            "bloom_level": genai.types.Schema(type=genai.types.Type.STRING),
            "question_type": genai.types.Schema(type=genai.types.Type.STRING, description="MCQ, short_answer, problem_solving, true_false"),
            "past_questions": genai.types.Schema(type=genai.types.Type.ARRAY, items=genai.types.Schema(type=genai.types.Type.STRING)),
            "instructor_dna": genai.types.Schema(type=genai.types.Type.OBJECT),
            "course_context": genai.types.Schema(type=genai.types.Type.STRING),
            "count": genai.types.Schema(type=genai.types.Type.INTEGER)
        },
        required=["topic", "bloom_level", "question_type"]
    )
)

map_youtube_resources = genai.types.FunctionDeclaration(
    name="map_youtube_resources",
    description="Maps a curriculum topic to PSAU-approved YouTube channels.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "topic_query": genai.types.Schema(type=genai.types.Type.STRING),
            "course_code": genai.types.Schema(type=genai.types.Type.STRING),
            "max_results": genai.types.Schema(type=genai.types.Type.INTEGER),
            "language_preference": genai.types.Schema(type=genai.types.Type.STRING)
        },
        required=["topic_query", "course_code"]
    )
)

assess_cognitive_profile = genai.types.FunctionDeclaration(
    name="assess_cognitive_profile",
    description="Updates student cognitive model and recommends a specialization path based on the session.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "user_id": genai.types.Schema(type=genai.types.Type.STRING),
            "session_data": genai.types.Schema(
                type=genai.types.Type.OBJECT,
                properties={
                    "questions_attempted": genai.types.Schema(type=genai.types.Type.INTEGER),
                    "time_per_question": genai.types.Schema(type=genai.types.Type.ARRAY, items=genai.types.Schema(type=genai.types.Type.NUMBER)),
                    "correct_topics": genai.types.Schema(type=genai.types.Type.ARRAY, items=genai.types.Schema(type=genai.types.Type.STRING)),
                    "failed_topics": genai.types.Schema(type=genai.types.Type.ARRAY, items=genai.types.Schema(type=genai.types.Type.STRING)),
                    "bloom_performance": genai.types.Schema(type=genai.types.Type.OBJECT)
                }
            )
        },
        required=["user_id", "session_data"]
    )
)

nebras_tools = [analyze_curriculum_chunk, generate_exam_questions, map_youtube_resources, assess_cognitive_profile]
