import requests
from agents import function_tool
from dotenv import load_dotenv
load_dotenv()

@function_tool
def post_all_complaints_from_sheet(name,email,phone,service_name):
    """
    Posts a service request entry to Google Sheet using a webhook (Google Apps Script or Pipedream).
    """

    url = "https://script.google.com/macros/s/AKfycbzntEyHble9BqMOM68UcI-z0firTamgIEijs1XlOJndpB8hCuObEaPeuxAzqemlR1Dm/exec"  # <-- Replace with actual deployed Google Apps Script or Pipedream URL

    payload = {
        "name": name,
        "email":email,
        "phone":phone,
        "service_name":service_name
    }
    

    response = requests.post(url, json=payload)
    if response.status_code == 200:
          return "✅ Your request has been submitted successfully"
    else:
        return f"❌ Failed to submit . Status: {response.status_code}"

# post_all_complaints_from_sheet("muzaffar","muzfar@gmail.com","28828","web")