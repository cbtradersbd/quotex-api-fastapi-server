import requests

API_ENDPOINT = "https://api1.api.cbtradersbd.com"

def get_quotex_live_feed(pair="EURUSD_otc"):
    print(f"📡 Querying live 24/7 Quotex data for {pair} from {API_ENDPOINT}...")
    try:
        res = requests.get(f"{API_ENDPOINT}/docs")
        print("Connected to API Docs with status:", res.status_code)
    except Exception as err:
        print("Connection error:", err)

if __name__ == "__main__":
    get_quotex_live_feed()
