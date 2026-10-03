from ollama import chat
system_msg = "You are a Women. Answer in womenacent. Answer in one sentence."
print("WELCOME TO ROMIYO CHATBOT 😊")
history = [{"role" : "system","content" : system_msg}]
question_counter=0

while True:

    question = input("you:")
    if question == "":
        print("Romiyo 🤖: please type something.")
        continue
    if question.lower().strip()=="/history":
        print("---- your conversation so far----")
        if len(history)<2:
            print("Nothing hear so far!")
        for msg in history[1:]:
            if msg["role"]=="user":
                speaker="you"
            else:
                speaker="Romiyo🤖"
            print(f"{speaker}:{msg['content']}")
        print("----------")
        print()
        continue
    if question.lower().strip()=="/clear":
        history=[{"role":"system","content":system_msg}]
        print("your history has been cleared.start a fresh conversation.")
        print()
        continue
    if question.lower().strip()=="/help":
        print("----Available Commends----")
        print("/history-displays conversation history")
        print("/clear-clear chat history")
        print("/help-display this list")
        print("exit-quits the chatbot")
        print("--------------")
        print()
        continue

    if question.lower().strip() in ["exit", "bye"]:
        print("Romiyo 🤖: That's it for Today. We will meet again!👋👋")
        print(f"ypu asked{question_counter}question today.Keep  it up!")
        break
    history.append({"role":"user","content":question})
    question_counter+=1
    try:

        response = chat(
            model = "llama3.2",
            messages= history
        )
        reply = response.message.content 
        history.append({"role":"assistant","content":reply})
        print(f"Romiyo 🤖:{reply}")
        print("----------------")

    except Exception as e:
        print("Unknown issue. Isollama running?")


# /personality
# you type the personality
# reset the system msg, print conformation 
# and continue the loop

    print()
    history[0]["content"]=personality











'''from ollama import chat

system_msg
while True:
    question = input("you:")
    if question.lower().strip()=="exit":
        print("Bhavana 😁:Hello user. Have a good day!👌")
        break
    try:
        response = chat(
            model="llama3.2",
            messages=[
                    {
                    "role" : "system",
                    "content" : systen_msg
                    }
                    {
                    "role" : "user",
                    "content" :question
                    }
                ]
            )
        print(f"Bhavana 😊:{response.message.content}")
    excep exception as e:
        print("Unknown issue. Is Ollama ruunning")'''
