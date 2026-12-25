import re
supportGraph = {
    "Helpdesk": ["Admissions Office", "Student Affairs", "Transport Office", "Sports Complex"],
    "Admissions Office": ["Admission Counter", "Scholarship Desk"],
    "Student Affairs": ["Hostel Office"],
    "Transport Office": ["Bus Pass Counter"],
    "Sports Complex": ["Sports Office"],
    "Sports Office": ["Team Registration Desk"],
    "Admission Counter": [],
    "Scholarship Desk": [],
    "Hostel Office": [],
    "Bus Pass Counter": [],
    "Team Registration Desk": []
}

categoryKeywords = {
    "admission": ["admission", "admissions", "apply", "merit"],
    "scholarship": ["scholarship", "scholarships", "financial", "aid"],
    "hostel": ["hostel", "room", "accommodation"],
    "transport": ["bus", "transport", "pass", "pickup"],
    "sports": ["sports", "cricket", "football", "team", "trials"]
}

categoryService = {
    "admission": "Admission Counter",
    "scholarship": "Scholarship Desk",
    "hostel": "Hostel Office",
    "transport": "Bus Pass Counter",
    "sports": "Team Registration Desk"
}

categoryResponse = {
    "admission": "Visit the Admission Counter to apply or check your merit list.",
    "scholarship": "Ask the Scholarship Desk about forms and last dates.",
    "hostel": "Go to the Hostel Office to book a room.",
    "transport": "Get your bus pass from the Bus Pass Counter.",
    "sports": "Join a team at the Team Registration Desk."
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

    if len(tokens) == 0:
        print("Assistant: Please type your question.")
        return

    category = classifyQuery(tokens)
    print("Category:", category)

    if category == "unknown":
        print("Assistant: Sorry, I did not understand. Try admission, hostel, bus, scholarship or sports.")
        return

    service = categoryService[category]
    route = bfs("Helpdesk", service)

    print("Route:", makeRouteText(route))
    print("Assistant:", categoryResponse[category])

def runHelpdesk():
    print("Campus Helpdesk Assistant. Type quit to stop.")

    while True:
        query = input("Student: ")

        if query.strip().lower() == "quit":
            print("Assistant: Goodbye!")
            break

        answerQuery(query)
        print()

runHelpdesk()