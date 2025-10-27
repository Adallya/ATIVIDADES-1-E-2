from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

from django.http import HttpResponse

def produto(request, nome):
    return HttpResponse(f"Produto: {nome.replace('-', ' ').title()}", content_type='text/plain; charset=utf-8')