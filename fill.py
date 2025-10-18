# step5_fillcomplex.py
import requests, os, sys, json

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

URL = "https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/fillcomplex"

payload = {
    "state_code": "26",
    "dist_code": "1",   
    "ajax_req": "true",
    "app_token": "c57fee4a74fcd3c40357f25e0849dfde4f78ab88522305f9035da20c892eaa74",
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
        resp = sess.post(URL, data=payload, headers=headers, timeout=20)
    except Exception as e:
        print("Request error:", e)
        sys.exit(1)

    print("HTTP status:", resp.status_code)
    out_path = os.path.join(OUT_DIR, "complex_response.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(resp.text)

    print("Saved response to", out_path)
    print("\n--- first 400 chars ---\n")
    print(resp.text[:400])

if __name__ == "__main__":
    run()
