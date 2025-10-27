from django.shortcuts import render
from django.http import HttpResponse

def lista_pedidos(request):
    return HttpResponse("Lista de pedidos")

def detalhe_pedido(request, pedido_id):
    return HttpResponse(f"Detalhes do pedido {pedido_id}")