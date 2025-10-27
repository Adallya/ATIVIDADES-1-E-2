from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from datetime import datetime

def agenda(request, data):
    """
    Versão simplificada - apenas valida e exibe a data
    """
    try:
        data_obj = datetime.strptime(data, '%Y-%m-%d').date()
        return HttpResponse(f"""
        <div style="text-align: center; padding: 50px;">
            <h1>✅ Data Válida</h1>
            <p>Data: <strong>{data}</strong></p>
            <p>Formato: YYYY-MM-DD</p>
            <p>Validado com: datetime.strptime('{data}', '%Y-%m-%d')</p>
            <a href="/">Voltar</a>
        </div>
        """)
    except ValueError:
        return HttpResponse("Data inválida. Use o formato YYYY-MM-DD", status=400)