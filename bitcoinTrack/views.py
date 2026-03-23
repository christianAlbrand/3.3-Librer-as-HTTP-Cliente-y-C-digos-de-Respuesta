# crypto_app/views.py
import requests
from django.shortcuts import render

def mercado_global(request):
    url = "https://api.coinpaprika.com/v1/global"
    context = {}
    
    try:
        response = requests.get(url, timeout=5)  # timeout opcional
        context['status_code'] = response.status_code

        if response.status_code == 200:
            data = response.json()
            context['data'] = {
                "market_cap_usd": data.get('market_cap_usd'),
                "volume_24h_usd": data.get('volume_24h_usd'),
                "btc_dominance_percentage": data.get('bitcoin_dominance_percentage'),
                "btc_market_cap_date": data.get('market_cap_ath_date'),
            }
            context['message'] = "¡Datos obtenidos correctamente!"
        elif response.status_code == 404:
            context['data'] = None
            context['message'] = "Recurso no encontrado (404)."
        elif response.status_code in [401, 403]:
            context['data'] = None
            context['message'] = "Acceso denegado o no autorizado (401/403)."
        elif response.status_code == 500:
            context['data'] = None
            context['message'] = "Error interno del servidor (500)."
        else:
            context['data'] = None
            context['message'] = f"Ocurrió un error inesperado ({response.status_code})."
            
    except requests.exceptions.RequestException as e:
        context['status_code'] = "No disponible"
        context['data'] = None
        context['message'] = f"Ocurrió un error al realizar la solicitud: {e}"

    return render(request, "bitcoinTrack/index.html", context)