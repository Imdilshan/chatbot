# Web search Agent
import json

def save_json(chat_history):
    with open("query_chat_history.json", "w") as file:
        json.dump(chat_history, file, indent=4)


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
    return llm.invoke(query).content

# Query classifier
def query_classifier(query):
    system_prompt = """
    You are a query classifier, your responsibility is to classify the user input.
    for example:
    if user question contains anything related to mathematics
    then respond only with "math" word only.
    if the user question is not related to mathematics, then response "web" word only.
    """

    messages = [SystemMessage(content=system_prompt),
                HumanMessage(content=query)]

    result = llm.invoke(messages)
    return result.content


print("Welcome to the Gen AI workshop")
while True:
    query = input("Enter your query: ")
    if query.lower() == "exit" or query.lower() == "quit":
        break
    classifier = query_classifier(query)
    if classifier == "math":
        print("Mathe agent is being called")
        math_response = math_agent(query, classifier[1])
        print(f"{query} and the answer is {math_response}")
    elif classifier == "web":
        print("web agent is being called")
        web_result = web_agent(query)
        print(web_result)
    else:
        print("Unable to Classify")

    chat_history["HumanMessage"].append(query)
    chat_history["AIMessage"].append(response)
    save_json(chat_history)