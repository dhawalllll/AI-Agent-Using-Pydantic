from pydantic import BaseModel
class UserQuery(BaseModel):
    question: str

class AgentAnswer(BaseModel):
    answer: str
    success: bool

class SimpleAIAgent:
    def think(self, query: UserQuery):
        q = query.question.lower()
        if "hello"  in q:
            return AgentAnswer(
                answer = "Hello! How can I help you?",
                success = True
            )
        
        elif "python" in q:
            return AgentAnswer(
                answer="Python is a powerful programming language.",
                success = True
            )
        elif "bye" in q:
            return AgentAnswer(
                answer = "Goodbye!",
                success = True

            )
        else:
            return AgentAnswer(
                answer = "Sorry, I don't understand.",
                success = False
            )
        
agent = SimpleAIAgent()

while True:
    user = input("You : ")
    if user.lower() == "exit":
        break
    request = UserQuery(
        question = user
    )

    response = agent.think(request)

    print("Agent :", response.answer)
    
