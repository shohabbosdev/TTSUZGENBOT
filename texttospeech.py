import requests
import urllib3
from config import ttsurl

def texttospeech(message):
    try:
        headers = {"Content-Type": "application/json"}
        data = {"text": message}
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        response = requests.post(ttsurl, headers=headers, json=data, verify=False, timeout=30)

        if response.status_code == 200:
            return response.content
        else:
            raise Exception(f"Server xatosi: {response.status_code}")

    except requests.exceptions.RequestException as e:
        raise Exception(f"URL xatosi: {str(e)}")
    except Exception as e:
        raise Exception(f"Boshqa xato: {str(e)}")