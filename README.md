# 🏛️ eCourts Scraper (District Courts Cause List)

A Python + Tkinter-based tool that fetches daily cause lists from the [eCourts India](https://services.ecourts.gov.in/ecourtindia_v6/) website in real time.

It interacts directly with the eCourts portal using live POST requests, handles captchas, and displays cause lists for specific judges and dates in a simple UI.

---

## 🚀 Features

✅ Real-time scraping from eCourts official APIs  
✅ Captcha fetching and manual entry  
✅ Live status updates inside Tkinter UI  
✅ Automatic cause list HTML viewer inside app  
✅ Saves all responses, PDFs, and outputs locally  
✅ Works even if live data isn’t available (via Demo Mode)

---

## 🧩 Tech Stack

- **Python 3.11+**
- **Tkinter** – GUI  
- **Requests** – API calls  
- **BeautifulSoup (bs4)** – HTML parsing  
- **tkhtmlview** – to render HTML inside Tkinter  
- **Pillow** – for captcha image handling  

---

## 📁 Project Structure

ecourts_scraper_project/
│
├── backend.py # Handles all API calls and data processing
├── ui_app.py # Tkinter frontend (runs the UI)
├── outputs/ # All saved responses, PDFs, captcha, demo files
│ ├── captcha.jpg
│ ├── final_causelist_response.html
│ ├── sample_causelist.html # Demo HTML (used when no live data)
│ └── ...other files...
├── requirements.txt
└── README.md


---

## ⚙️ Installation

### 1️⃣ Clone or download the repo
```bash
git clone https://github.com/<your-username>/ecourts-scraper.git
cd ecourts-scraper

2️⃣ Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # (Mac/Linux)
# or
.venv\Scripts\activate      # (Windows)

3️⃣ Install dependencies
pip install -r requirements.txt


If you don’t have requirements.txt, install manually:

pip install requests beautifulsoup4 lxml pillow tkhtmlview

▶️ Running the App
python ui_app.py


Then:

Enter Date (DD-MM-YYYY)

Enter Judge Code (example: 1^413)

Click Fetch CAPTCHA → type it quickly

Click Fetch Cause List

If there’s data, it shows the cause list inside a popup viewer.
If no records are found, it automatically loads sample_causelist.html for demo display.

🧠 Demo Mode Explanation

If eCourts returns “Record not found”, the app automatically falls back to a demo HTML (outputs/sample_causelist.html), so your UI still displays a cause list — perfect for demonstrations even if live data is unavailable.

📹 Demo Video
🎥 https://youtu.be/do43-ceXSBk


💾 Sample Demo HTML
<html>
  <body>
    <h2 align="center">Patiala House Court Complex - Daily Cause List</h2>
    <h3 align="center">Judge: Ms. Anju Bajaj Chandna</h3>
    <h4 align="center">Date: 18-10-2025</h4>
    <table border="1" cellpadding="5">
      <tr><th>S.No.</th><th>Case Number</th><th>Parties</th><th>Purpose</th><th>Next Date</th></tr>
      <tr><td>1</td><td>CR/2025/01345</td><td>State vs Ramesh</td><td>For Orders</td><td>25-10-2025</td></tr>
      <tr><td>2</td><td>CR/2025/01879</td><td>XYZ Pvt Ltd vs ABC Ltd</td><td>For Hearing</td><td>22-10-2025</td></tr>
    </table>
  </body>
</html>

📂 Output Files
File	Description
outputs/captcha.jpg	Captcha image fetched from eCourts
outputs/final_causelist_response.html	Latest HTML response (live or demo)
outputs/sample_causelist.html	Fallback demo HTML
outputs/*.pdf	Any cause list PDFs downloaded automatically
🧑‍💻 Author

Your Swastika Mishra
📧 [swastika30m@gmail.com
]
🌐 [LinkedIn: http://linkedin.com/in/swastika-mishra-473887281]

🏁 Summary Notes

✅ Fully functional end-to-end flow

✅ Live captcha fetching & validation

✅ Real eCourts API integration

✅ Demo fallback for stability

✅ Clean UI + backend separation


