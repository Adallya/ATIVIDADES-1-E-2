from django.shortcuts import render
from django.http import HttpResponse

def soma(request, num1, num2):
    return HttpResponse(f"Resultado: {num1 + num2}")