from django.shortcuts import render

from django.http import HttpResponse
import re

def email(request, email):
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    email = email.rstrip('/')

    if re.match(email_regex, email):
        partes = email.split('@')
        usuario = partes[0]
        dominio = partes[1]
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>E-mail Válido: {email}</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                    background: #f5f5f5;
                }}
                .container {{
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                    text-align: center;
                }}
                .success {{
                    color: #27ae60;
                    font-size: 2em;
                }}
                .email {{
                    font-size: 1.5em;
                    margin: 20px 0;
                    padding: 15px;
                    background: #ecf0f1;
                    border-radius: 5px;
                }}
                .analysis {{
                    background: #f8f9fa;
                    padding: 15px;
                    border-radius: 5px;
                    margin: 20px 0;
                    text-align: left;
                }}
                .btn {{
                    display: inline-block;
                    padding: 10px 20px;
                    background: #3498db;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                    margin: 10px;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="success">✅ E-mail Válido</div>
                <div class="email">{email}</div>
                
                <div class="analysis">
                    <h3>📊 Análise do E-mail:</h3>
                    <p><strong>Usuário:</strong> {usuario}</p>
                    <p><strong>Domínio:</strong> {dominio}</p>
                </div>
            </div>
        </body>
        </html>
        """
        return HttpResponse(html)
    else:
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>E-mail Inválido: {email}</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                    background: #f5f5f5;
                }}
                .container {{
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                    text-align: center;
                }}
                .error {{
                    color: #e74c3c;
                    font-size: 2em;
                }}
                .email {{
                    font-size: 1.5em;
                    margin: 20px 0;
                    padding: 15px;
                    background: #fdeaea;
                    border-radius: 5px;
                    color: #e74c3c;
                }}
                .info {{
                    background: #f8f9fa;
                    padding: 15px;
                    border-radius: 5px;
                    margin: 20px 0;
                }}
                .btn {{
                    display: inline-block;
                    padding: 10px 20px;
                    background: #3498db;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                    margin: 10px;
                }}
                .examples {{
                    background: #e8f4fd;
                    padding: 15px;
                    border-radius: 5px;
                    margin: 20px 0;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="error">❌ E-mail Inválido</div>
                <div class="email">{email}</div>
                
                <div class="info">
                    <h3>ℹ️ Informações:</h3>
                    <p>O e-mail <strong>"{email}"</strong> não corresponde ao padrão esperado.</p>
                    <p><strong>Formato esperado:</strong> usuario@dominio.extensao</p>
                </div>
            </div>
        </body>
        </html>
        """
        return HttpResponse(html, status=400)