import requests
import time
import os
from pathlib import Path
from html import unescape
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader

env = Environment(loader=FileSystemLoader('templates'))
def fetch_problem_number(slug):
    """Extract problem number from problem page HTML."""
    url = f"https://leetcode.com/problems/{slug}/"
    try:
        resp = requests.get(url)
        soup = BeautifulSoup(resp.text, "html.parser")

        # Search for title like "1. Two Sum"
        h1 = soup.find("div", {"data-cy": "question-title"})
        if h1:
            text = h1.text.strip()
            if "." in text:
                number = text.split(".", 1)[0].strip()
                return number
    except Exception as e:
        print(f"    Couldn't fetch problem number for {slug}: {e}")
    return None


def get_top_150_slugs():
    return [
        "two-sum",
        "best-time-to-buy-and-sell-stock",
        "contains-duplicate",
        "product-of-array-except-self",
        "maximum-subarray",
        "maximum-product-subarray",
        "find-minimum-in-rotated-sorted-array",
        "search-in-rotated-sorted-array",
        "3sum",
        "container-with-most-water",
        "climbing-stairs",
        "coin-change",
        "longest-increasing-subsequence",
        "longest-common-subsequence",
        "word-break",
        "combination-sum",
        "house-robber",
        "house-robber-ii",
        "decode-ways",
        "unique-paths",
        "jump-game",
        "merge-intervals",
        "insert-interval",
        "non-overlapping-intervals",
        "meeting-rooms",
        "meeting-rooms-ii",
        "reverse-linked-list",
        "merge-two-sorted-lists",
        "reorder-list",
        "remove-nth-node-from-end-of-list",
        "copy-list-with-random-pointer",
        "linked-list-cycle",
        "find-the-duplicate-number",
        "lrucache",
        "merge-k-sorted-lists",
        "reverse-nodes-in-k-group",
        "binary-search",
        "search-a-2d-matrix",
        "koko-eating-bananas",
        "find-minimum-in-rotated-sorted-array",
        "search-in-rotated-sorted-array",
        "time-based-key-value-store",
        "design-twitter",
        "find-median-from-data-stream",
        "maximum-depth-of-binary-tree",
        "same-tree",
        "invert-binary-tree",
        "subtree-of-another-tree",
        "lowest-common-ancestor-of-a-binary-search-tree",
        "lowest-common-ancestor-of-a-binary-tree",
        "binary-tree-level-order-traversal",
        "binary-tree-right-side-view",
        "count-good-nodes-in-binary-tree",
        "validate-binary-search-tree",
        "kth-smallest-element-in-a-bst",
        "construct-binary-tree-from-preorder-and-inorder-traversal",
        "binary-tree-maximum-path-sum",
        "serialize-and-deserialize-binary-tree",
        "implement-trie-prefix-tree",
        "add-and-search-word-data-structure-design",
        "word-search-ii",
        "number-of-islands",
        "max-area-of-island",
        "surrounded-regions",
        "word-search",
        "pacific-atlantic-water-flow",
        "rotting-oranges",
        "walls-and-gates",
        "accounts-merge",
        "longest-substring-without-repeating-characters",
        "longest-repeating-character-replacement",
        "minimum-window-substring",
        "valid-anagram",
        "group-anagrams",
        "valid-parentheses",
        "valid-palindrome",
        "longest-palindromic-substring",
        "palindromic-substrings",
        "encode-and-decode-strings",
        "maximum-frequency-stack",
        "evaluate-reverse-polish-notation",
        "generate-parentheses",
        "daily-temperatures",
        "car-fleet",
        "largest-rectangle-in-histogram",
        "min-stack",
        "valid-parenthesis-string",
        "implement-queue-using-stacks",
        "number-of-connected-components-in-an-undirected-graph",
        "graph-valid-tree",
        "course-schedule",
        "course-schedule-ii",
        "pacific-atlantic-water-flow",
        "redundant-connection",
        "network-delay-time",
        "minimum-height-trees",
        "alien-dictionary",
        "cheapest-flights-within-k-stops",
        "reconstruct-itinerary",
        "word-ladder",
        "flood-fill",
        "clone-graph",
        "shortest-path-in-binary-matrix",
        "path-with-minimum-effort",
        "surrounded-regions",
        "number-of-islands",
        "rotting-oranges",
        "walls-and-gates",
        "merge-k-sorted-lists",
        "sort-an-array",
        "top-k-frequent-elements",
        "kth-largest-element-in-an-array",
        "meeting-rooms",
        "meeting-rooms-ii",
        "task-scheduler",
        "design-add-and-search-words-data-structure",
        "implement-trie-prefix-tree",
        "longest-word-in-dictionary",
        "word-search-ii",
        "maximum-depth-of-binary-tree",
        "diameter-of-binary-tree",
        "invert-binary-tree",
        "binary-tree-level-order-traversal",
        "serialize-and-deserialize-binary-tree",
        "subtree-of-another-tree",
        "balanced-binary-tree",
        "validate-binary-search-tree",
        "kth-smallest-element-in-a-bst",
        "lowest-common-ancestor-of-a-binary-search-tree",
        "construct-binary-tree-from-preorder-and-inorder-traversal",
        "binary-tree-maximum-path-sum",
        "binary-tree-right-side-view",
        "house-robber",
        "house-robber-ii",
        "delete-and-earn",
        "maximum-product-subarray",
        "longest-increasing-subsequence",
        "partition-equal-subset-sum",
        "unique-paths",
        "coin-change",
        "minimum-path-sum",
        "edit-distance",
        "target-sum",
        "word-break",
        "combination-sum-iv",
        "maximum-subarray",
        "jump-game",
        "climbing-stairs",
        "decode-ways",
        "integer-break",
        "best-time-to-buy-and-sell-stock",
        "best-time-to-buy-and-sell-stock-ii",
        "best-time-to-buy-and-sell-stock-with-cooldown",
        "longest-common-subsequence",
        "distinct-subsequences",
        "interleaving-string",
        "unique-binary-search-trees",
        "different-ways-to-add-parentheses"
    ]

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
    resp = requests.post(url, json=query, headers=headers)
    data = resp.json()
    return data["data"]["question"]

def download_and_replace_images(html_content, slug, image_dir):
    soup = BeautifulSoup(html_content, "html.parser")
    for img in soup.find_all("img"):
        src = img.get("src")
        if src and src.startswith("https://"):
            image_name = f"{slug}_{os.path.basename(src.split('?')[0])}"
            image_path = image_dir / image_name

            # Download image if not already downloaded
            if not image_path.exists():
                try:
                    print(f"    Downloading image: {src}")
                    img_resp = requests.get(src)
                    img_resp.raise_for_status()
                    with open(image_path, "wb") as f:
                        f.write(img_resp.content)
                except Exception as e:
                    print(f"    Failed to download {src}: {e}")
                    continue

            # Replace src in HTML
            img["src"] = f"images/{image_name}"
    return str(soup)

def save_problem_html(problem, slug, output_dir, image_dir):
    template = env.get_template("problem_template.html")
    content = unescape(problem["content"])
    content = download_and_replace_images(content, slug, image_dir)
    html = template.render(title=problem["title"], content=content, difficulty=problem["difficulty"])
    with open(output_dir / f"{slug}.html", "w", encoding="utf-8") as f:
        f.write(html)

def save_index_html(all_problems, output_dir):
    template = env.get_template("index_template.html")
    grouped = {"Easy": [], "Medium": [], "Hard": []}
    for prob in all_problems:
        grouped[prob['difficulty']].append(prob)
    html = template.render(problems=grouped)
    with open(output_dir / "index.html", "w", encoding="utf-8") as f:
        f.write(html)

def main():
    output_dir = Path("leetcode_html")
    image_dir = output_dir / "images"
    output_dir.mkdir(exist_ok=True)
    image_dir.mkdir(exist_ok=True)

    slugs = get_top_150_slugs()
    all_problems = []

    for slug in slugs:
        try:
            print(f"Fetching {slug}...")
            problem = get_problem_data(slug)
            save_problem_html(problem, slug, output_dir, image_dir)
            all_problems.append({
                "slug": slug,
                "title": problem["title"],
                "difficulty": problem["difficulty"]
            })
            time.sleep(0.5)
        except Exception as e:
            print(f"Error with {slug}: {e}")

    save_index_html(all_problems, output_dir)
    print("✅ All done!")

if __name__ == "__main__":
    main()
