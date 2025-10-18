# try_today.py
from datetime import datetime
from zoneinfo import ZoneInfo
import json, requests, os

BASE = "https://services.ecourts.gov.in/ecourtindia_v6/"
URL = BASE + "?p=cause_list/submitCauseList"
sess = requests.Session()
sess.headers.update({"User-Agent":"Mozilla/5.0","X-Requested-With":"XMLHttpRequest"})

today = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y")
payload = {
    "CL_court_no":"1^5",        # keep same judge or change as needed
    "causelist_date": today,
    "cause_list_captcha_code":"",  # leave blank to fetch captcha first (see auto script)
    "court_name_txt":"5-Sh. Puneet Pahwa-ASJ/SPECIAL.JUDGE(NDPS)",
    "state_code":"26", "dist_code":"1", "court_complex_code":"1260001",
    "est_code":"cicri","civ":"","selprevdays":"0","ajax_req":"true","app_token":""
}

r = sess.post(URL, data=payload)
print("status:", r.status_code)
print(r.text[:800])
