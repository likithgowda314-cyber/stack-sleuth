import requests
import html
import re

def fetch_top_answer(query: str) -> str:
    """Fetch the top accepted answer from StackOverflow for a given query."""
    # 1. Search for a relevant StackOverflow question
    search_url = "https://api.stackexchange.com/2.3/search/advanced"
    params = {
        "order": "desc",
        "sort": "relevance",
        "q": query,
        "site": "stackoverflow",
        "filter": "withbody",
        "pagesize": 3
    }
    
    try:
        response = requests.get(search_url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()
    except Exception:
        return None
        
    if not data.get("items"):
        return None
        
    # Prefer an accepted answer, or just the top score
    best_item = None
    for item in data["items"]:
        if item.get("is_answered") and item.get("accepted_answer_id"):
            best_item = item
            break
            
    if not best_item:
        best_item = data["items"][0]
        
    # 2. Fetch the actual answer if we found an accepted_answer_id
    answer_id = best_item.get("accepted_answer_id")
    if not answer_id:
        return f"[Question found but no accepted answer] {html.unescape(best_item.get('title', ''))}\nLink: {best_item.get('link')}"
        
    answer_url = f"https://api.stackexchange.com/2.3/answers/{answer_id}"
    answer_params = {
        "order": "desc",
        "sort": "activity",
        "site": "stackoverflow",
        "filter": "withbody"
    }
    
    try:
        ans_resp = requests.get(answer_url, params=answer_params, timeout=5)
        ans_resp.raise_for_status()
        ans_data = ans_resp.json()
        if ans_data.get("items"):
            # Clean up raw markdown/html slightly for terminal rendering
            raw_body = ans_data["items"][0].get("body_markdown", ans_data["items"][0].get("body", ""))
            # Strip excessive HTML if present (API returns HTML by default unless specified differently, but withbody can contain HTML)
            answer_body = html.unescape(raw_body)
            # Remove p tags
            answer_body = re.sub(r'</?p>', '\n', answer_body)
            answer_body = re.sub(r'<pre><code>', '```text\n', answer_body)
            answer_body = re.sub(r'</code></pre>', '\n```', answer_body)
            answer_body = re.sub(r'<code>(.*?)</code>', r'`\1`', answer_body)
            return f"**Solution Found:** {html.unescape(best_item.get('title', ''))}\n**Link:** {best_item.get('link')}\n\n{answer_body.strip()}"
    except Exception:
        pass
        
    return f"[Question found] {html.unescape(best_item.get('title', ''))}\nLink: {best_item.get('link')}"
