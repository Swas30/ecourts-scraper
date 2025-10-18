#reproduce POST and save raw response
import requests, os, sys, time

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

URL = "https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/fillDistrict"


payload = {
    "state_code": "26",
    "ajax_req": "true",
    "app_token": "1b30bbca3d9d75195d4708570aa04882b5dbcb3d4d02293a9afe447bba51787b",
}


headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
}

def fetch_and_save():
    sess = requests.Session()
    sess.headers.update({"User-Agent": headers["User-Agent"]})
    try:
        resp = sess.post(URL, data=payload, headers=headers, timeout=20)
    except Exception as e:
        print("Request failed:", e)
        sys.exit(1)

    print("HTTP status:", resp.status_code)
    if resp.status_code != 200:
        print("Non-200 status, inspect resp.text for details:")
        print(resp.text[:500])
        sys.exit(1)

    
    out_path = os.path.join(OUT_DIR, "raw_response.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(resp.text)

    print("Saved raw response to", out_path)
    print("\n--- first 500 chars of response ---\n")
    print(resp.text[:500])

if __name__ == "__main__":
    fetch_and_save()
