from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def usuario(request, nome, idade):
    return HttpResponse(f"Usuário: {nome.title()}, Idade: {idade} anos", content_type='text/plain; charset=utf-8')