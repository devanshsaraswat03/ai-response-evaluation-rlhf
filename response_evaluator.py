responses = {
    "response_A": "Python is a programming language used for AI and data science.",
    "response_B": "Python is a type of snake found in forests."
}

question = "What is Python in computer science?"

def evaluate_response(response):
    if "programming" in response.lower():
        return "Correct and relevant"
    return "Incorrect or less relevant"

for key, value in responses.items():
    print(key, ":", evaluate_response(value))
