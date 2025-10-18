# step9_parse_causelist.py
import json, os
from bs4 import BeautifulSoup

IN_PATH = "outputs/causelist_response.html"
OUT_PATH = "outputs/causelist_options.json"

def load_raw():
    with open(IN_PATH, "r", encoding="utf-8") as f:
        return f.read()

def parse(raw_text):
    j = json.loads(raw_text)
    html_fragment = j.get("cause_list", "")
    token = j.get("app_token")
    soup = BeautifulSoup(html_fragment, "lxml")
    options = []
    for opt in soup.find_all("option"):
        val = opt.get("value")
        text = opt.get_text(strip=True)
        # include disabled headings as label-only entries with value None
        disabled = opt.has_attr("disabled")
        if (not val or str(val).strip() == "") and disabled:
            options.append({"value": None, "label": text, "disabled": True})
            continue
        if not val or str(val).strip() == "":
            continue
        options.append({"value": str(val).strip(), "label": text, "disabled": disabled})
    return options, token

def save(options, token):
    payload = {"app_token": token, "options": options}
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
    return OUT_PATH

def main():
    raw = load_raw()
    options, token = parse(raw)
    if not options:
        print("No options parsed. Open", IN_PATH, "and inspect.")
        return
    out = save(options, token)
    print(f"Saved {len(options)} entries to {out}\n")
    print("First 8 entries (value : label) :")
    for o in options[:8]:
        print(" -", o["value"], ":", o["label"], "(disabled)" if o["disabled"] else "" )
    print("\nLatest app_token:", token)

if __name__ == "__main__":
    main()
