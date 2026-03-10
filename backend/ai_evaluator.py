import openai
import os
from typing import Dict

# Set your OpenAI API key here or use environment variable
openai.api_key = os.getenv("OPENAI_API_KEY", "your-api-key-here")

def evaluate_answer(question: str, answer: str) -> Dict[str, any]:
    """
    Evaluates the user's answer using OpenAI's GPT model.
    Returns a dictionary with score, strengths, weaknesses, and suggestions.
    """
    prompt = f"""
    You are an AI interview evaluator. Evaluate the following interview answer:

    Question: {question}

    Answer: {answer}

    Provide feedback in the following format:
    Score: [number out of 10]
    Strengths: [list key strengths]
    Weaknesses: [list key weaknesses]
    Suggestions: [provide suggestions for improvement]

    Be constructive and detailed.
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or gpt-4 if available
            messages=[
                {"role": "system", "content": "You are a helpful AI interview evaluator."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )

        feedback_text = response.choices[0].message.content.strip()

        # Parse the response (simple parsing, assuming the format is followed)
        lines = feedback_text.split('\n')
        score = 0
        strengths = ""
        weaknesses = ""
        suggestions = ""

        for line in lines:
            if line.startswith("Score:"):
                score_str = line.split(":")[1].strip()
                try:
                    score = int(score_str.split()[0])  # Extract number
                except ValueError:
                    score = 0
            elif line.startswith("Strengths:"):
                strengths = line.split(":", 1)[1].strip()
            elif line.startswith("Weaknesses:"):
                weaknesses = line.split(":", 1)[1].strip()
            elif line.startswith("Suggestions:"):
                suggestions = line.split(":", 1)[1].strip()

        return {
            "score": score,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "suggestions": suggestions
        }

    except Exception as e:
        # In case of error, return default feedback
        return {
            "score": 0,
            "strengths": "Unable to evaluate due to an error.",
            "weaknesses": "Unable to evaluate due to an error.",
            "suggestions": "Please try again or check your API key."
        }