import json
from agents.evaluation_agent import evaluation_agent


def evaluate_answer(question, answer):
    """
    Uses the AI evaluation agent to score a candidate's answer.
    """

    prompt = f"""
Interview Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer according to your instructions.
Return ONLY valid JSON.
"""

    response = evaluation_agent.run(prompt)

    try:
        scores = json.loads(response.content)
    except Exception:
        scores = {
            "communication": 7,
            "confidence": 7,
            "technical": 7,
            "leadership": 7,
            "feedback": "Unable to evaluate answer."
        }

    return scores