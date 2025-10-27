from django.shortcuts import render
from django.http import HttpResponse

def produto(request, categoria, nome):
    produtos_por_categoria = {
        'eletronicos': {
            'televisor': {
                'nome_completo': 'Televisor Smart TV 55" 4K',
                'preco': 'R$ 2.499,99',
                'descricao': 'Smart TV com resolução 4K, HDR e sistema Android TV'
            },
            'smartphone': {
                'nome_completo': 'Smartphone Android 128GB',
                'preco': 'R$ 1.299,99',
                'descricao': 'Smartphone com câmera tripla, 128GB de armazenamento'
            },
            'notebook': {
                'nome_completo': 'Notebook Intel i5 8GB RAM',
                'preco': 'R$ 3.199,99',
                'descricao': 'Notebook para trabalho e estudos com SSD 256GB'
            }
        },
        'moveis': {
            'sofa': {
                'nome_completo': 'Sofá Retrátil 3 Lugares',
                'preco': 'R$ 1.899,99',
                'descricao': 'Sofá retrátil em couro sintético, cor cinza'
            },
            'mesa': {
                'nome_completo': 'Mesa de Jantar 6 Lugares',
                'preco': 'R$ 1.299,99',
                'descricao': 'Mesa de jantar em madeira maciça'
            }
        },
        'livros': {
            'python': {
                'nome_completo': 'Python Fluente',
                'preco': 'R$ 89,99',
                'descricao': 'Livro sobre padrões e técnicas avançadas em Python'
            },
            'django': {
                'nome_completo': 'Django para Profissionais',
                'preco': 'R$ 79,99',
                'descricao': 'Guia completo de desenvolvimento web com Django'
            }
        }
    }

    if categoria in produtos_por_categoria:
        if nome in produtos_por_categoria[categoria]:
            produto = produtos_por_categoria[categoria][nome]
            
            html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>{produto['nome_completo']}</title>
                <style>
                    body {{ 
                        font-family: Arial, sans-serif; 
                        max-width: 800px; 
                        margin: 0 auto; 
                        padding: 20px;
                        background-color: #f5f5f5;
                    }}
                    .container {{
                        background: white;
                        padding: 30px;
                        border-radius: 10px;
                        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                    }}
                    h1 {{ 
                        color: #2c3e50; 
                        border-bottom: 3px solid #3498db;
                        padding-bottom: 10px;
                    }}
                    .categoria {{
                        background: #3498db;
                        color: white;
                        padding: 5px 10px;
                        border-radius: 5px;
                        display: inline-block;
                        margin-bottom: 10px;
                    }}
                    .preco {{
                        font-size: 1.5em;
                        color: #27ae60;
                        font-weight: bold;
                        margin: 15px 0;
                    }}
                    .descricao {{
                        line-height: 1.6;
                        color: #555;
                        font-size: 1.1em;
                    }}
                </style>
            </head>
            <body>
                <div class="container">
                    <span class="categoria">{categoria.title()}</span>
                    <h1>{produto['nome_completo']}</h1>
                    <div class="preco">{produto['preco']}</div>
                    <div class="descricao">
                        <p>{produto['descricao']}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            return HttpResponse(html)