
from agno.agent import Agent
from agno.models.groq import Groq

evaluation_agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),

    instructions="""
You are an HR Interview Evaluation Expert.

You will receive:

Interview Question
Candidate Answer

Evaluate ONLY the candidate answer.

Return ONLY valid JSON.

{
"communication":0-10,
"confidence":0-10,
"technical":0-10,
"leadership":0-10,
"feedback":"2-3 sentence constructive feedback"
}

Do not return markdown.
Do not explain.
Return only JSON.
"""
)