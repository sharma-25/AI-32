from ollama import chat
response=chat(
    model="llama3.2",
    messages=[
        {
            "role" : "user"
            "content" : "Explain me about Al full stack in 3 lines."
        }
    ]
)
print(response.message.content)