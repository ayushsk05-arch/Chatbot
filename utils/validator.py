def is_allowed(question):
    allowed_keywords = [
        "cyber", "law", "crime", "security", "digital",
        "uae", "united arab emirates",
        "netherlands", "ncsc",
        "new jersey", "njccic"
    ]

    question = question.lower()
    return any(word in question for word in allowed_keywords)
