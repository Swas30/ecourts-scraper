# step12_submit_causelist.py
import requests, os, sys

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

BASE = "https://services.ecourts.gov.in/ecourtindia_v6/"
URL = BASE + "?p=cause_list/submitCauseList"

# Replace this with the current captcha image URL (you’ll update it manually each time)
CAPTCHA_URL = "https://services.ecourts.gov.in/ecourtindia_v6/vendor/securimage/securimage_show.php?85c1c4577e436932ee2061c2fa779c8b"


# --- get captcha image ---
def fetch_captcha(session):
    r = session.get(CAPTCHA_URL, stream=True)
    path = os.path.join(OUT_DIR, "captcha.jpg")
    with open(path, "wb") as f:
        for chunk in r.iter_content(8192):
            f.write(chunk)
    print(f"Saved captcha image to {path}")
    print("Open that file, look at the letters/numbers, and type them below.")
    return input("Enter CAPTCHA: ").strip()

def run():
    sess = requests.Session()
    sess.headers.update({
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
    })

    captcha_code = fetch_captcha(sess)

    payload = {
        "CL_court_no": "1^5",
        "causelist_date": "18-10-2025",
        "cause_list_captcha_code": captcha_code,   # 👈 manual input
        "court_name_txt": "5-Sh. Puneet Pahwa-ASJ/SPECIAL.JUDGE(NDPS)",
        "state_code": "26",
        "dist_code": "1",
        "court_complex_code": "1260001",
        "est_code": "cicri",
        "civ": "",
        "selprevdays": "0",
        "ajax_req": "true",
        "app_token": "66953758c8b67094de6be07ae8b652b97bfdcf0934a70b84a0bb98c06e5c27fd",
    }

    resp = sess.post(URL, data=payload, timeout=30)
    print("HTTP status:", resp.status_code)
    print(resp.text[:600])  # print snippet
    out_path = os.path.join(OUT_DIR, "final_causelist_response.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(resp.text)
    print("Saved to", out_path)

if __name__ == "__main__":
    run()
