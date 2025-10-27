from django.shortcuts import render
from django.http import HttpResponse

def boas_vindas(request):
    return HttpResponse('Seja Bem-vindo ao meu site Django!')