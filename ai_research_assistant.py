# AI Research Assistant (Offline Simulation)
# This script simulates an AI agent that answers research questions using a mock knowledge base.

import random

# Mock knowledge base
knowledge_base = {
    "python": "Python is a versatile programming language used for web development, data science, automation, and AI.",
    "ai agents": "AI agents are autonomous programs that can perceive their environment, reason, and act to achieve goals.",
    "langchain": "LangChain is a framework for building applications powered by language models."
}

def ai_style_response(info):
    phrases = [
        "Here's what I found: ",
        "From my knowledge base: ",
        "Based on the data I have: "
    ]
    return random.choice(phrases) + info

def research_agent(question):
    question_lower = question.lower()
    for key in knowledge_base:
        if key in question_lower:
            return ai_style_response(knowledge_base[key])
    return "I'm not sure about that, but I can keep learning!"

if __name__ == "__main__":
    print("=== AI Research Assistant (Offline Mode) ===")
    user_question = input("Ask me anything: ")
    answer = research_agent(user_question)
    print("\nAI Agent:", answer)
