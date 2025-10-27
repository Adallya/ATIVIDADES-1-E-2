from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def download(request, nome, ext):
    mensagem = f"Baixando: {nome}.{ext}\n"
    mensagem += f"Tipo de arquivo: {ext.upper()}\n"
    mensagem += f"Status: Download simulado\n"
    
    return HttpResponse(mensagem, content_type='text/plain')