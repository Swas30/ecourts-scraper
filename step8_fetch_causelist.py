# step8_fetch_causelist.py
import requests, os, sys, time

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

BASE = "https://services.ecourts.gov.in/ecourtindia_v6/"
URL = BASE + "?p=cause_list/fillCauseList"

# --- PAYLOAD: use the exact keys you captured ---
payload = {
    "state_code": "26",
    "dist_code": "1",
    "court_complex_code": "1260001",
    "est_code": "",            # often empty; use the value you saw if present
    "search_act": "undefined", # copy exactly what you saw
    "ajax_req": "true",
    "app_token": "695610174ec7f2b8e9f582e9356a47bdd8e05c6e7a7d01b47c6ef7c2d785bd86",
}

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
}

def fetch():
    sess = requests.Session()
    sess.headers.update({"User-Agent": headers["User-Agent"]})

    # initial GET - helps get cookies or any session data
    try:
        sess.get(BASE, timeout=10)
    except Exception:
        # not fatal; continue to POST
        pass

    try:
        resp = sess.post(URL, data=payload, headers=headers, timeout=30)
    except Exception as e:
        print("POST request failed:", e)
        sys.exit(1)

    print("HTTP status:", resp.status_code)
    if resp.status_code != 200:
        print("Non-200 response; first 400 chars below for debugging:\n")
        print(resp.text[:400])
        sys.exit(1)

    out_path = os.path.join(OUT_DIR, "causelist_response.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(resp.text)

    print("Saved response to", out_path)
    print("\n--- first 600 chars of response ---\n")
    print(resp.text[:600])

if __name__ == "__main__":
    fetch()
