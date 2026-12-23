# Web search Agent
from ddgs import DDGS
from ddgs import DDGS

def web_agent(query):
    try:
        with DDGS() as ddgs:
            results = ddgs.text(
                query,
                max_results=3
            )

            return list(results)

    except Exception as e:
        print(f"Web Search Error: {e}")
        return []

# Math agent
def math_agent(query, operation):
    numbers = []
    words = query.split()
    for word in words:
        if word.isdigit():
            numbers.append(word)
    if operation == "add":
        return int(numbers[0]) + int(numbers[1])
    elif operation == "subtract":
        return int(numbers[0]) - int(numbers[1])
    elif operation == "multiply":
        return int(numbers[0]) * int(numbers[1])
    elif operation == "divide":
            return int(numbers[0]) / int(numbers[1])
    else:
         None

# Query classifier
def query_classifier(query):
    tool = None
    operations = ["add", "multiply", "divide", "subtract"]
    words = query.split()
    for word in words:
        if word.isdigit():
            tool = "math"
        if word in operations:
            operation = word
    if tool == "math":
        return [tool, operation]
    else:
        return ["web"]


print("Welcome to the Gen AI workshop")
while True:
    query = input("Enter your query: ")
    if query.lower() == "exit" or query.lower() == "quit":
        break
    classifier = query_classifier(query)
    if classifier[0] == "math":
        print("Mathe agent is being called")
        math_response = math_agent(query, classifier[1])
        print(f"{query} and the answer is {math_response}")
    elif classifier[0] == "web":
        print("web agent is being called")
        web_result = web_agent(query)
        print(web_result)
    else:
        print("Unable to Classify")