from django.shortcuts import render

import os
import requests
import chainecho
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.csrf import csrf_exempt

COINGECKO_API = "https://api.coingecko.com/api/v3/simple/price"

COINS = [
    "bitcoin", "ethereum", "ripple", "cardano",
    "dogecoin", "binancecoin", "solana",
]

def index(request):
    return render(request, "index.html")

@require_GET
@csrf_exempt  # Optional, depending on how you use the endpoint
def chainecho_news(request):
    try:
        api_key = os.getenv('CHAINECHO_API_KEY')  # Or settings.CHAINECHO_API_KEY
        api = chainecho.API(api_key)
        data = api.getLatestNews(limit=100)
        return JsonResponse(data, safe=False)
    except requests.exceptions.RequestException as e:
        print("Error fetching data from Chainecho:", e)
        return JsonResponse({"error": "Failed to fetch data from Chainecho"}, status=500)
    
@require_GET
def crypto_ticker(request):
    try:
        coin_ids = ",".join(COINS)
        url = f"{COINGECKO_API}?ids={coin_ids}&vs_currencies=usd&include_24hr_change=true"
        r = requests.get(url, timeout=8)
        r.raise_for_status()

        data = r.json()
        return JsonResponse({
            "success": True,
            "data": data
        })

    except Exception as e:
        print("Error fetching CoinGecko:", e)
        return JsonResponse({
            "success": False,
            "error": "coingecko_unavailable"
        }, status=503)