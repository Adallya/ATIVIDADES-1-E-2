from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, HttpResponseBadRequest

POSTS = [
    {
        'ano': '2025',
        'mes': '10',
        'slug': 'django-urlconf-avancado',
        'titulo': 'Django URLConf Avançado',
        'conteudo': 'Aprendendo sobre rotas complexas com re_path no Django.',
        'autor': 'Dev Django'
    },
    {
        'ano': '2025',
        'mes': '09',
        'slug': 'python-dicas-produtividade',
        'titulo': 'Python: Dicas de Produtividade',
        'conteudo': 'Melhore sua produtividade com essas dicas Python.',
        'autor': 'Pythonista'
    },
    {
        'ano': '2024',
        'mes': '12',
        'slug': 'introducao-django',
        'titulo': 'Introdução ao Django',
        'conteudo': 'Começando com o framework web Django.',
        'autor': 'Iniciante Django'
    }
]

def lista_posts(request):
    """Exibe a lista de todos os posts"""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Blog - Lista de Posts</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
            .post { border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px; }
            .data { color: #666; font-size: 0.9em; }
            .titulo { color: #333; text-decoration: none; font-size: 1.2em; font-weight: bold; }
            .titulo:hover { color: #007bff; }
        </style>
    </head>
    <body>
        <h1>📝 Blog - Todos os Posts</h1>
    """
    
    for post in POSTS:
        html += f"""
        <div class="post">
            <a href="/blog/post/{post['ano']}/{post['mes']}/{post['slug']}/" class="titulo">
                {post['titulo']}
            </a>
            <div class="data">Publicado em {post['mes']}/{post['ano']} por {post['autor']}</div>
            <p>{post['conteudo']}</p>
        </div>
        """
    
    html += """
    </body>
    </html>
    """
    
    return HttpResponse(html)

def post(request, ano, mes, slug):
    """Exibe um post específico com validação de ano e mês"""
    
    # Validação do ano (2000-2030)
    if not (2000 <= int(ano) <= 2030):
        return HttpResponseBadRequest(
            f"<h1>Erro 400</h1><p>Ano inválido: {ano}. Deve estar entre 2000 e 2030.</p>"
        )
    
    # Validação do mês (01-12)
    if not (1 <= int(mes) <= 12):
        return HttpResponseBadRequest(
            f"<h1>Erro 400</h1><p>Mês inválido: {mes}. Deve estar entre 01 e 12.</p>"
        )
    
    # Buscar o post pelos parâmetros
    post_encontrado = None
    for post in POSTS:
        if (post['ano'] == ano and 
            post['mes'] == mes and 
            post['slug'] == slug):
            post_encontrado = post
            break
    
    # Se não encontrou o post
    if not post_encontrado:
        return HttpResponse(
            f"<h1>Post não encontrado</h1>"
            f"<p>Não foi possível encontrar o post {slug} de {mes}/{ano}.</p>"
            f'<p><a href="/blog/">Voltar para lista de posts</a></p>',
            status=404
        )
    
    # Renderizar o post encontrado
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{post_encontrado['titulo']}</title>
        <style>
            body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
            .header {{ border-bottom: 2px solid #007bff; padding-bottom: 10px; margin-bottom: 20px; }}
            .data {{ color: #666; font-size: 0.9em; }}
            .voltar {{ display: inline-block; margin-top: 20px; padding: 10px 15px; background: #007bff; color: white; text-decoration: none; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>{post_encontrado['titulo']}</h1>
            <div class="data">
                📅 Publicado em {mes}/{ano} | ✍️ Por {post_encontrado['autor']}
            </div>
        </div>
        
        <div class="conteudo">
            <p>{post_encontrado['conteudo']}</p>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)