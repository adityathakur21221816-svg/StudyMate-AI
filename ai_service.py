
from groq import Groq
import json


class AIService:

    def __init__(self, api_key):

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Check your .env file."
            )

        self.client = Groq(api_key=api_key)
        self.model = "openai/gpt-oss-120b"

    # ---------------------------------------------
    # COMMON AI GENERATION
    # ---------------------------------------------

    def generate(self, prompt, max_tokens=2500):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=max_tokens
        )

        return response.choices[0].message.content.strip()

    # ---------------------------------------------
    # JSON PARSER
    # ---------------------------------------------

    def _parse_json_array(self, response):

        cleaned = response.strip()

        if cleaned.startswith("```"):

            cleaned = cleaned.replace(
                "```json", "", 1
            )

            cleaned = cleaned.replace(
                "```", ""
            ).strip()

        start = cleaned.find("[")
        end = cleaned.rfind("]")

        if start == -1 or end == -1:

            raise ValueError(
                "AI did not return valid JSON. Please try again."
            )

        try:

            data = json.loads(
                cleaned[start:end + 1]
            )

        except json.JSONDecodeError as error:

            raise ValueError(
                "AI returned invalid JSON. Please try again."
            ) from error

        if not isinstance(data, list):

            raise ValueError(
                "AI response must be a JSON list."
            )

        return data

    # ---------------------------------------------
    # SUMMARY
    # ---------------------------------------------

    def generate_summary(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Summarize the following PDF in simple English.

Rules:
1. Use clear headings.
2. Use bullet points.
3. Explain in easy language.
4. Highlight important concepts.
5. Keep the summary well formatted.
6. Use only the provided PDF.

PDF:
{pdf_text}
"""

        return self.generate(
            prompt,
            max_tokens=2500
        )

    # ---------------------------------------------
    # NOTES
    # ---------------------------------------------

    def generate_notes(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Create useful study notes from the PDF.

Rules:
1. Use clear headings.
2. Use bullet points.
3. Keep notes concise.
4. Highlight important concepts.
5. Use simple English.
6. Include important definitions and examples.
7. Use only the provided PDF.

PDF:
{pdf_text}
"""

        return self.generate(
            prompt,
            max_tokens=2500
        )

    # ---------------------------------------------
    # QUIZ
    # ---------------------------------------------

    def generate_quiz(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Create exactly 10 multiple-choice questions
using ONLY the PDF content.

Return ONLY a valid JSON array.

Use this exact structure:

[
    {{
        "question": "Question text?",
        "options": [
            "A) First option",
            "B) Second option",
            "C) Third option",
            "D) Fourth option"
        ],
        "answer": "A"
    }}
]

Rules:
1. Exactly 10 questions.
2. Exactly 4 options per question.
3. Answer must be A, B, C, or D.
4. One correct answer per question.
5. Use simple English.
6. Do not use information outside the PDF.

PDF:
{pdf_text}
"""

        response = self.generate(
            prompt,
            max_tokens=3000
        )

        quiz_data = self._parse_json_array(response)

        if len(quiz_data) != 10:

            raise ValueError(
                "Quiz must contain exactly 10 questions."
            )

        for item in quiz_data:

            if not isinstance(item, dict):

                raise ValueError(
                    "Invalid quiz question format."
                )

            if not all(
                key in item
                for key in ["question", "options", "answer"]
            ):

                raise ValueError(
                    "A quiz question is missing required fields."
                )

            if not isinstance(item["question"], str) or not item["question"].strip():

                raise ValueError(
                    "Quiz question cannot be empty."
                )

            if not isinstance(item["options"], list) or len(item["options"]) != 4:

                raise ValueError(
                    "Every question must have exactly 4 options."
                )

            if not all(
                isinstance(option, str) and option.strip()
                for option in item["options"]
            ):

                raise ValueError(
                    "Quiz options cannot be empty."
                )

            item["answer"] = str(
                item["answer"]
            ).strip().upper()

            if item["answer"] not in ["A", "B", "C", "D"]:

                raise ValueError(
                    "Invalid correct answer in quiz."
                )

        return quiz_data

    # ---------------------------------------------
    # FLASHCARDS
    # ---------------------------------------------

    def generate_flashcards(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Create exactly 10 useful study flashcards
using ONLY the PDF content.

Return ONLY a valid JSON array.

Use this exact structure:

[
    {{
        "front": "Question or concept",
        "back": "Clear and simple answer"
    }}
]

Rules:
1. Exactly 10 flashcards.
2. Front must contain a question, term, or concept.
3. Back must contain its correct explanation.
4. Use simple English.
5. Keep answers short and useful for revision.
6. Cover important topics from the PDF.
7. Do not use information outside the PDF.

PDF:
{pdf_text}
"""

        response = self.generate(
            prompt,
            max_tokens=2500
        )

        cards = self._parse_json_array(response)

        if len(cards) != 10:

            raise ValueError(
                "Flashcards must contain exactly 10 cards."
            )

        for card in cards:

            if not isinstance(card, dict):

                raise ValueError(
                    "Invalid flashcard format."
                )

            if not all(
                key in card
                for key in ["front", "back"]
            ):

                raise ValueError(
                    "A flashcard is missing front or back."
                )

            if not isinstance(card["front"], str) or not card["front"].strip():

                raise ValueError(
                    "Flashcard question cannot be empty."
                )

            if not isinstance(card["back"], str) or not card["back"].strip():

                raise ValueError(
                    "Flashcard answer cannot be empty."
                )

        return cards

    # ---------------------------------------------
    # RAG-BASED PDF CHAT
    # ---------------------------------------------

    def chat_with_pdf(
        self,
        pdf_text,
        question,
        rag_service=None
    ):

        if not question or not question.strip():

            raise ValueError(
                "Please enter a question."
            )

        relevant_context = ""

        # Retrieve relevant PDF sections

        if rag_service is not None and rag_service.is_ready:

            results = rag_service.retrieve(
                question,
                top_k=4
            )

            relevant_context = "\n\n".join(
                result["text"]
                for result in results
            )

        # Fallback if RAG has no relevant result

        if not relevant_context:

            relevant_context = pdf_text

        prompt = f"""
You are StudyMate AI, an accurate PDF study assistant.

Answer the user's question using ONLY the supplied PDF context.

Rules:
1. Give a clear and simple answer.
2. Explain difficult concepts in easy English.
3. Use bullet points when helpful.
4. Do not invent facts.
5. If the answer is not available in the supplied context,
reply exactly:
"I couldn't find this information in the uploaded PDF."

PDF CONTEXT:
{relevant_context}

QUESTION:
{question}
"""

        return self.generate(
            prompt,
            max_tokens=1500
        )
