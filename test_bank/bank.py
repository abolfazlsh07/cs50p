def value(greeting):
    # The same greeting thresholds are tested in the course assignment.
    greeting = greeting.strip().lower()
    if greeting.startswith("hello"):
        return 0
    if greeting.startswith("h"):
        return 20
    return 100