import requests
import os
from pathlib import Path
import time
from html import unescape

# Sample list of problem slugs (you can add more)
PROBLEM_SLUGS = [
    "two-sum",
    "add-two-numbers",
    "longest-substring-without-repeating-characters"
]

# HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: auto; padding: 20px; }}
        h1 {{ color: #2c3e50; }}
        .difficulty {{ font-weight: bold; color: {color}; }}
        .content {{ margin-top: 20px; }}
    </style>
</head>
<body>
    <h1>{title}</h1>
    <p class="difficulty">Difficulty: {difficulty}</p>
    <div class="content">{content}</div>
</body>
</html>
"""

def get_problem_data(slug):
    url = "https://leetcode.com/graphql"
    headers = {
        "Content-Type": "application/json",
        "Referer": f"https://leetcode.com/problems/{slug}/"
    }
    query = {
        "operationName": "questionData",
        "variables": {"titleSlug": slug},
        "query": """
        query questionData($titleSlug: String!) {
            question(titleSlug: $titleSlug) {
                title
                content
                difficulty
            }
        }
        """
    }

    response = requests.post(url, json=query, headers=headers)
    data = response.json()
    
    if "errors" in data:
        raise ValueError(f"Error fetching {slug}: {data['errors']}")

    return data["data"]["question"]

def save_html(problem, output_dir="leetcode_html"):
    title = problem["title"]
    content = unescape(problem["content"])  # decode HTML entities
    difficulty = problem["difficulty"]
    
    color_map = {
        "Easy": "green",
        "Medium": "orange",
        "Hard": "red"
    }
    color = color_map.get(difficulty, "black")

    html = HTML_TEMPLATE.format(
        title=title,
        difficulty=difficulty,
        content=content,
        color=color
    )

    Path(output_dir).mkdir(parents=True, exist_ok=True)
    file_path = os.path.join(output_dir, f"{title.lower().replace(' ', '-')}.html")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Saved: {file_path}")

def main():
    for slug in PROBLEM_SLUGS:
        try:
            print(f"Fetching {slug}...")
            problem = get_problem_data(slug)
            save_html(problem)
            time.sleep(1)  # polite delay to avoid getting blocked
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
