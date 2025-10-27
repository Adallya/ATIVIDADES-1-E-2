from django.shortcuts import render

# Create your views here.
from django.http import HttpResponseRedirect, HttpResponseBadRequest
from django.urls import reverse

def site(request, dominio):
    """
    Redireciona para um domínio se ele terminar com .com ou .org
    """
    if not dominio.endswith(('.com', '.org')):
        return HttpResponseBadRequest("Domínio deve terminar com .com ou .org")
    
    url_destino = f"https://{dominio}"
    return HttpResponseRedirect(url_destino)