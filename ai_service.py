from groq import Groq


class AIService:

    def __init__(self, api_key):

        self.client = Groq(api_key=api_key)

        self.model = "llama-3.3-70b-versatile"

    def generate(self, prompt):

        response = self.client.chat.completions.create(

            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.3,
            max_tokens=1200
        )

        return response.choices[0].message.content

    def generate_summary(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Summarize the following PDF in simple English.

Rules:

1. Use headings.
2. Use bullet points.
3. Explain in easy language.
4. Highlight important concepts.
5. Keep the summary well formatted.

PDF:

{pdf_text}
"""

        return self.generate(prompt)

    def generate_notes(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Create short study notes from the PDF.

Rules:

1. Use headings.
2. Use bullet points.
3. Keep notes concise.
4. Highlight important concepts.
5. Use simple English.

PDF:

{pdf_text}
"""

        return self.generate(prompt)

    def generate_quiz(self, pdf_text):

        prompt = f"""
You are StudyMate AI.

Generate exactly 10 multiple-choice questions (MCQs) from the PDF.

Rules:

1. Use simple English.
2. Number every question.
3. Leave one blank line after every question.
4. Put every option on a separate line.
5. Format options exactly like this:

A) Option One
B) Option Two
C) Option Three
D) Option Four

6. After every question write:

Correct Answer: A) Option One

7. Leave one blank line before the next question.
8. Do NOT write everything in one paragraph.
9. Do NOT skip line breaks.
10. Keep the formatting clean and readable.

PDF:

{pdf_text}
"""

        return self.generate(prompt)

    def chat_with_pdf(self, pdf_text, question):

        prompt = f"""
You are StudyMate AI.

Answer the question using ONLY the information available in the PDF.

If the answer is not available in the PDF, reply:

"I couldn't find this information in the uploaded PDF."

PDF:

{pdf_text}

Question:

{question}
"""

        return self.generate(prompt)