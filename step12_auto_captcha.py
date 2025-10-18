# step12_auto_captcha.py
import requests, os, sys, json, time
from bs4 import BeautifulSoup

OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

BASE = "https://services.ecourts.gov.in/ecourtindia_v6/"
SUBMIT_URL = BASE + "?p=cause_list/submitCauseList"
# This endpoint when called without captcha will return the div_captcha + app_token
# We replicate the same POST but omit the captcha field so server returns the captcha info.
INIT_PAYLOAD = {
    "CL_court_no": "1^5",
    "causelist_date": "18-10-2025",
    "cause_list_captcha_code": "",   # empty to trigger captcha return
    "court_name_txt": "5-Sh. Puneet Pahwa-ASJ/SPECIAL.JUDGE(NDPS)",
    "state_code": "26",
    "dist_code": "1",
    "court_complex_code": "1260001",
    "est_code": "cicri",
    "civ": "",
    "selprevdays": "0",
    "ajax_req": "true",
    # app_token can be left blank or old; server will return new token in response
    "app_token": "",
}
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
}

def get_captcha_info(sess):
    # initial POST to get captcha_html & app_token (server responds with errormsg + div_captcha)
    r = sess.post(SUBMIT_URL, data=INIT_PAYLOAD, headers=HEADERS, timeout=20)
    r.raise_for_status()
    j = r.json()
    div_html = j.get("div_captcha", "")
    token = j.get("app_token", "")
    if not div_html:
        print("No captcha info returned. Response:", r.text[:400])
        return None, None
    # parse div_html to find captcha img src
    soup = BeautifulSoup(div_html, "lxml")
    img = soup.find("img", id="captcha_image")
    if not img or not img.get("src"):
        print("Captcha image not found in div_captcha.")
        return None, token
    src = img["src"]
    # build absolute URL
    if src.startswith("/"):
        src = "https://services.ecourts.gov.in" + src
    return src, token

def download_image(sess, url, path):
    r = sess.get(url, stream=True, timeout=20)
    r.raise_for_status()
    with open(path, "wb") as f:
        for chunk in r.iter_content(8192):
            if chunk:
                f.write(chunk)

def main():
    sess = requests.Session()
    sess.headers.update({"User-Agent": HEADERS["User-Agent"]})

    # 1) Get captcha info & token
    src, token = get_captcha_info(sess)
    if not src:
        print("Failed to obtain captcha URL.")
        return

    img_path = os.path.join(OUT_DIR, "captcha.jpg")
    download_image(sess, src, img_path)
    print("Captcha image saved to", img_path)
    print("Open that file, read the characters, then paste them below.")
    captcha_code = input("Enter CAPTCHA: ").strip()

    # 2) submit the form with the captcha and latest token
    payload = {
    "CL_court_no": "1^413",
    "causelist_date": "18-10-2025",
    "court_name_txt": "413-Ms. Sukhvinder Kaur-Principal District and Sessions Judge -  North-East District",
    "state_code": "26",
    "dist_code": "1",
    "court_complex_code": "1260001",
    "est_code": "cicri",
    "civ": "",
    "selprevdays": "0",
    "ajax_req": "true",
    "app_token": token,
}


    r2 = sess.post(SUBMIT_URL, data=payload, headers=HEADERS, timeout=30)
    r2.raise_for_status()
    print("HTTP status:", r2.status_code)
    # save result
    out_path = os.path.join(OUT_DIR, "final_causelist_response.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(r2.text)
    print("Saved final response to", out_path)
    print("\n--- first 600 chars ---\n")
    print(r2.text[:600])

if __name__ == "__main__":
    main()
