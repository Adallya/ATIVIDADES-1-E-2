from django.shortcuts import render
from django.http import HttpResponse

def lista_clientes(request):
    return HttpResponse("Lista de clientes")

def detalhe_cliente(request, cliente_id):
    return HttpResponse(f"Detalhes do cliente {cliente_id}")