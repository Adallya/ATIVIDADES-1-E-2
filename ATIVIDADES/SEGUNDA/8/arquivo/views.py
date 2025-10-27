from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, HttpResponseBadRequest
import os

def arquivo(request, nome, ext):
    if ext not in ['pdf', 'txt', 'docx']:
        return HttpResponseBadRequest("Extensão de arquivo não permitida")
    
    conteudos = {
        'pdf': f"Conteúdo simulado do arquivo PDF: {nome}.pdf",
        'txt': f"Conteúdo simulado do arquivo de texto: {nome}.txt\nLinha 1\nLinha 2\nLinha 3",
        'docx': f"Conteúdo simulado do documento Word: {nome}.docx"
    }
    
    response = HttpResponse(conteudos[ext])
    
    return response