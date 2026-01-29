from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import os

llm = ChatGroq(
    api_key=os.environ["GROQ_API_KEY"],
    model="llama-3.1-8b-instant",
    temperature=0.7
)

prompt = PromptTemplate(
    input_variables=["user_input"],
    template="You are a helpful assistant. Answer the following:\n{user_input}"
)

chain = prompt | llm

print("🤖 CLI Chatbot (Groq) — type 'exit' to quit")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Bye 👋")
        break

    response = chain.invoke({"user_input": user_input})
    print("Chatbot:", response.content)
