from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def perfil(request, nome=None):
    """
    Versão simplificada - apenas exibe a mensagem básica
    """
    if nome:
        mensagem = f"Usuário: {nome.title()}"
    else:
        mensagem = "Visitante"
    
    return HttpResponse(mensagem, content_type='text/plain; charset=utf-8')