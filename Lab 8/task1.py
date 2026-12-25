import re
supportGraph = {
    "Helpdesk": ["IT Support", "Accounts Office", "Academic Office", "Library"],
    "IT Support": ["Password Reset Desk", "WiFi Desk"],
    "Accounts Office": ["Fee Counter"],
    "Academic Office": ["Exam Section"],
    "Exam Section": ["Result Desk"],
    "Library": ["Book Issue Desk"],
    "Password Reset Desk": [],
    "WiFi Desk": [],
    "Fee Counter": [],
    "Result Desk": [],
    "Book Issue Desk": []
}

categoryKeywords = {
    "password": ["password", "login", "forgot"],
    "wifi": ["wifi", "wi", "fi", "internet"],
    "fees": ["fee", "fees", "pay", "challan"],
    "result": ["result", "results", "marks", "grade"],
    "library": ["library", "book", "books"]
}

categoryService = {
    "password": "Password Reset Desk",
    "wifi": "WiFi Desk",
    "fees": "Fee Counter",
    "result": "Result Desk",
    "library": "Book Issue Desk"
}

categoryResponse = {
    "password": "Reset your password at the Password Reset Desk.",
    "wifi": "Visit the WiFi Desk to fix your internet problem.",
    "fees": "Pay or check your fee at the Fee Counter.",
    "result": "Ask the Result Desk about your results.",
    "library": "Get your books from the Book Issue Desk."
}

def cleanQuery(query):
    return re.findall(r"\w+", query.lower())

def classifyQuery(tokens):
    bestCategory = "unknown"
    bestCount = 0

    for category in categoryKeywords:
        count = 0
        for word in tokens:
            if word in categoryKeywords[category]:
                count = count + 1

        if count > bestCount:
            bestCount = count
            bestCategory = category

    return bestCategory

def bfs(start, goal):
    queue = [(start, [start])]
    visited = [start]

    while queue:
        node, path = queue.pop(0)

        if node == goal:
            return path

        for child in supportGraph[node]:
            if child not in visited:
                visited.append(child)
                queue.append((child, path + [child]))

    return None

def makeRouteText(route):
    routeText = ""
    for place in route:
        if routeText == "":
            routeText = place
        else:
            routeText = routeText + " -> " + place
    return routeText

def answerQuery(query):
    tokens = cleanQuery(query)
    print("Tokens:", tokens)

    if len(tokens) == 0:
        print("Assistant: Please type your question.")
        return

    category = classifyQuery(tokens)
    print("Category:", category)

    if category == "unknown":
        print("Assistant: Sorry, I did not understand. Try password, fee, wifi, result or library.")
        return

    service = categoryService[category]
    route = bfs("Helpdesk", service)

    print("Route:", makeRouteText(route))
    print("Assistant:", categoryResponse[category])

def runCampusGuide():
    print("Student Campus Guide. Type quit to stop.")

    while True:
        query = input("Student: ")

        if query.strip().lower() == "quit":
            print("Assistant: Goodbye!")
            break

        answerQuery(query)
        print()

runCampusGuide()