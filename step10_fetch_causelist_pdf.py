# step10_fetch_causelist_pdf.py
import requests, os, sys, time

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

BASE = "https://services.ecourts.gov.in/ecourtindia_v6/"
URL = BASE + "?p=cause_list/getCauseListPDF"   # or sometimes /getCauseList depending on response

payload = {
    "state_code": "26",
    "dist_code": "1",
    "court_complex_code": "1260001",
    "court_code": "1^5",     # 👈 replace with the value of the judge you picked
    "for_date": "18-10-2025",  # you can test with today's date; use same format as website
    "app_token": "160908e1db5fab173e4af455fc2664211555916bd6ee1d0ee7a9dc5962625f58",
    "ajax_req": "true",
}

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
}

def run():
    sess = requests.Session()
    sess.headers.update({"User-Agent": headers["User-Agent"]})

    try:
        sess.get(BASE, timeout=10)
        resp = sess.post(URL, data=payload, headers=headers, timeout=30)
    except Exception as e:
        print("Request failed:", e)
        sys.exit(1)

    print("HTTP status:", resp.status_code)
    if resp.status_code != 200:
        print("Non-200; first 300 chars:\n", resp.text[:300])
        return

    out_path = os.path.join(OUT_DIR, "judge_causelist_raw.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(resp.text)

    print("Saved raw cause list response to", out_path)
    print("\n--- first 600 chars ---\n")
    print(resp.text[:600])

if __name__ == "__main__":
    run()
