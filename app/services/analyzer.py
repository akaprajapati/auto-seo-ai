def analyze_seo(data: dict):
    score = 0
    issues = []

    if not data.get("title"):
        issues.append("Missing title")
    else:
        score += 30

    if not data.get("meta_description"):
        issues.append("Missing meta description")
    else:
        score += 30

    if not data.get("headings"):
        issues.append("No headings found")
    else:
        score += 20

    if len(data.get("content", "")) < 300:
        issues.append("Content too short")
    else:
        score += 20

    return {
        "score": score,
        "issues": issues,
        "data": data
    }