from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def artigo(request, slug):
    """
    Versão simplificada para teste
    """
    return HttpResponse(f"""
    <div style="max-width: 600px; margin: 50px auto; padding: 30px; background: white; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); text-align: center;">
        <h1 style="color: #2c3e50;">📖 Artigo: {slug}</h1>
        <p style="color: #666; margin: 20px 0;">Slug capturado com sucesso!</p>
        <div style="background: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0;">
            <strong>Slug:</strong> {slug}<br>
            <strong>Caracteres:</strong> {len(slug)}
        </div>
        <a href="/" style="display: inline-block; padding: 10px 20px; background: #3498db; color: white; text-decoration: none; border-radius: 5px;">🏠 Voltar</a>
    </div>
    """)