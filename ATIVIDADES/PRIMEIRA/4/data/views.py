from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def data(request, ano, mes):
    if 1 <= mes <= 12:
        return HttpResponse(f"Ano: {ano}, Mês: {mes}")
    else:
        return HttpResponse("Mês inválido! Deve estar entre 1 e 12.")