# step6_parse_complex.py
import json, os
from bs4 import BeautifulSoup

IN_PATH = "outputs/complex_response.html"   # file you saved earlier
OUT_PATH = "outputs/complex_list.json"

def load_raw():
    with open(IN_PATH, "r", encoding="utf-8") as f:
        return f.read()

def parse_and_extract(raw_text):
    """
    The saved response is a JSON-like string, for example:
    {"complex_list":"<option ...>...</option>","status":1,"app_token":"..."}
    We load it as JSON, then parse the HTML inside the 'complex_list' key.
    """
    j = json.loads(raw_text)
    html_fragment = j.get("complex_list", "")
    # Use BeautifulSoup to parse the fragment and pick <option> tags
    soup = BeautifulSoup(html_fragment, "lxml")
    options = []
    for opt in soup.find_all("option"):
        val = opt.get("value")
        text = opt.get_text(strip=True)
        # Skip empty/select placeholder
        if not val or val.strip() == "":
            continue
        options.append({"value": val.strip(), "label": text})
    return options, j.get("app_token")

def save_options(options, token):
    payload = {"app_token": token, "complexes": options}
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
    return OUT_PATH

def main():
    raw = load_raw()
    options, token = parse_and_extract(raw)
    if not options:
        print("No options found. Open", IN_PATH, "and check the content.")
        return
    out_file = save_options(options, token)
    print(f"Found {len(options)} complex option(s). Saved to {out_file}\n")
    print("Sample:")
    for o in options:
        print(" -", o["value"], ":", o["label"])
    print("\nLatest app_token (for next POST):", token)

if __name__ == "__main__":
    main()
