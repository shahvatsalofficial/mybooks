import os, requests

endpoint = os.environ["AZURE_VISION_ENDPOINT"].rstrip("/")
url = f"{endpoint}/computervision/imageanalysis:analyze?api-version=2024-02-01&features=caption"
headers = {"Ocp-Apim-Subscription-Key": os.environ["AZURE_VISION_KEY"]}
resp = requests.post(url, headers=headers, json={"url": "https://aka.ms/azsdk/image-analysis/sample.jpg"}, timeout=10)
print(resp.json()["captionResult"])
