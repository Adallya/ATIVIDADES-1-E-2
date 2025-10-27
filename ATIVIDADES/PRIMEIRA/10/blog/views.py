from django.http import HttpResponse
from django.urls import reverse

# Dados simulados do blog (mantido igual)
POSTS_BLOG = [
    {
        'id': 1,
        'titulo': 'Introdução ao Django',
        'slug': 'introducao-ao-django',
        'conteudo': 'Django é um framework web Python de alto nível que permite o desenvolvimento rápido de sites seguros e maintaináveis. Desenvolvido por programadores experientes, o Django cuida de grande parte do trabalho do desenvolvimento web, então você pode focar em escrever seu aplicativo sem precisar reinventar a roda.',
        'resumo': 'Aprenda os conceitos básicos do Django framework.',
        'autor': 'João Silva',
        'data_publicacao': '2024-01-15',
        'ano': 2024,
        'categoria': 'Desenvolvimento Web'
    },
    {
        'id': 2,
        'titulo': 'Python para Iniciantes',
        'slug': 'python-para-iniciantes',
        'conteudo': 'Python é uma linguagem de programação versátil e poderosa, ideal para iniciantes devido à sua sintaxe clara e legível. Neste guia, vamos explorar os conceitos fundamentais da linguagem Python, desde variáveis e estruturas de controle até funções e programação orientada a objetos.',
        'resumo': 'Guia completo para começar com Python.',
        'autor': 'Maria Santos',
        'data_publicacao': '2024-02-10',
        'ano': 2024,
        'categoria': 'Python'
    },
    {
        'id': 3,
        'titulo': 'Django REST Framework',
        'slug': 'django-rest-framework',
        'conteudo': 'Crie APIs RESTful poderosas com Django REST Framework. O DRF é um kit de ferramentas poderoso e flexível para construir APIs Web. Com ele, você pode serializar dados, implementar autenticação, permissões e muito mais, tudo de forma simples e elegante.',
        'resumo': 'Como criar APIs usando DRF.',
        'autor': 'João Silva',
        'data_publicacao': '2023-11-20',
        'ano': 2023,
        'categoria': 'APIs'
    }
]

def index(request):
    """Página inicial do blog - lista todos os posts"""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Blog - Posts Recentes</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                background-color: #f8f9fa;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
            }
            header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 2rem 0;
                text-align: center;
                margin-bottom: 2rem;
                border-radius: 10px;
            }
            header h1 {
                font-size: 2.5rem;
                margin-bottom: 0.5rem;
            }
            header p {
                font-size: 1.1rem;
                opacity: 0.9;
            }
            .posts-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 2rem;
                margin-bottom: 3rem;
            }
            .post-card {
                background: white;
                border-radius: 10px;
                padding: 1.5rem;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            .post-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2);
            }
            .post-card h2 {
                color: #2c3e50;
                margin-bottom: 1rem;
                font-size: 1.3rem;
            }
            .post-meta {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 1rem;
                font-size: 0.9rem;
                color: #666;
            }
            .autor {
                color: #667eea;
                font-weight: 600;
                text-decoration: none;
            }
            .autor:hover {
                text-decoration: underline;
            }
            .categoria {
                background: #e9ecef;
                padding: 0.3rem 0.8rem;
                border-radius: 20px;
                font-size: 0.8rem;
            }
            .resumo {
                color: #555;
                margin-bottom: 1rem;
                line-height: 1.5;
            }
            .ler-mais {
                display: inline-block;
                background: #667eea;
                color: white;
                padding: 0.5rem 1rem;
                text-decoration: none;
                border-radius: 5px;
                font-weight: 500;
                transition: background 0.3s ease;
            }
            .ler-mais:hover {
                background: #5a6fd8;
            }
            .stats {
                background: white;
                padding: 1.5rem;
                border-radius: 10px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                margin-bottom: 2rem;
            }
            .stats h2 {
                color: #2c3e50;
                margin-bottom: 1rem;
            }
            .autores-list {
                display: flex;
                gap: 1rem;
                flex-wrap: wrap;
            }
            .autor-tag {
                background: #667eea;
                color: white;
                padding: 0.5rem 1rem;
                border-radius: 20px;
                text-decoration: none;
                font-size: 0.9rem;
            }
            .autor-tag:hover {
                background: #5a6fd8;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>📝 Meu Blog</h1>
                <p>Compartilhando conhecimento sobre desenvolvimento web</p>
            </header>
            
            <div class="stats">
                <h2>📊 Estatísticas do Blog</h2>
                <p>Total de posts: <strong>""" + str(len(POSTS_BLOG)) + """</strong></p>
                <p>Autores ativos: <strong>""" + str(len(set(post['autor'] for post in POSTS_BLOG))) + """</strong></p>
                
                <h3 style="margin-top: 1rem;">Autores:</h3>
                <div class="autores-list">
    """
    
    # Lista de autores - CORREÇÃO: usar nomes das URLs sem namespace
    autores = sorted(set(post['autor'] for post in POSTS_BLOG))
    for autor in autores:
        html += f'<a href="/blog/autor/{autor}/" class="autor-tag">{autor}</a>'
    
    html += """
                </div>
            </div>
            
            <div class="posts-grid">
    """
    
    # Lista de posts (ordenados por data mais recente)
    for post in sorted(POSTS_BLOG, key=lambda x: x['data_publicacao'], reverse=True):
        html += f"""
                <div class="post-card">
                    <h2>{post['titulo']}</h2>
                    <div class="post-meta">
                        <a href="/blog/autor/{post['autor']}/" class="autor">👤 {post['autor']}</a>
                        <span class="categoria">{post['categoria']}</span>
                    </div>
                    <div class="post-meta">
                        <span>📅 {post['data_publicacao']}</span>
                    </div>
                    <p class="resumo">{post['resumo']}</p>
                    <a href="/blog/post/{post['ano']}/{post['slug']}/" class="ler-mais">Ler mais →</a>
                </div>
        """
    
    html += """
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)

def post(request, ano, slug):
    """Página individual de um post"""
    # Encontra o post pelo ano e slug
    post_encontrado = None
    for post in POSTS_BLOG:
        if post['ano'] == ano and post['slug'] == slug:
            post_encontrado = post
            break
    
    if not post_encontrado:
        return HttpResponse(f"""
        <div style="text-align: center; padding: 50px;">
            <h1>Post não encontrado</h1>
            <p>O post com slug "{slug}" do ano {ano} não foi encontrado.</p>
            <p><a href="/blog/" style="color: #667eea;">← Voltar para o blog</a></p>
        </div>
        """, status=404)
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{post_encontrado['titulo']} - Blog</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.7;
                color: #333;
                background-color: #f8f9fa;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
            }}
            .post-header {{
                background: white;
                padding: 2rem;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                margin-bottom: 2rem;
            }}
            .post-header h1 {{
                color: #2c3e50;
                font-size: 2.2rem;
                margin-bottom: 1rem;
            }}
            .post-meta {{
                display: flex;
                gap: 2rem;
                color: #666;
                margin-bottom: 1rem;
                flex-wrap: wrap;
            }}
            .autor {{
                color: #667eea;
                text-decoration: none;
                font-weight: 600;
            }}
            .categoria {{
                background: #e9ecef;
                padding: 0.3rem 0.8rem;
                border-radius: 20px;
                font-size: 0.9rem;
            }}
            .post-content {{
                background: white;
                padding: 2rem;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                line-height: 1.8;
            }}
            .post-content p {{
                margin-bottom: 1.5rem;
            }}
            .navigation {{
                display: flex;
                justify-content: space-between;
                margin-top: 2rem;
                padding-top: 2rem;
                border-top: 1px solid #eee;
            }}
            .btn {{
                display: inline-block;
                padding: 0.8rem 1.5rem;
                background: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-weight: 500;
                transition: background 0.3s ease;
            }}
            .btn:hover {{
                background: #5a6fd8;
            }}
        </style>
    </head>
    <body>
        <div class="post-header">
            <h1>{post_encontrado['titulo']}</h1>
            <div class="post-meta">
                <a href="/blog/autor/{post_encontrado['autor']}/" class="autor">👤 {post_encontrado['autor']}</a>
                <span>📅 {post_encontrado['data_publicacao']}</span>
                <span class="categoria">{post_encontrado['categoria']}</span>
            </div>
        </div>
        
        <div class="post-content">
            <p>{post_encontrado['conteudo']}</p>
            
            <div class="navigation">
                <a href="/blog/" class="btn">← Voltar para o blog</a>
                <a href="/blog/autor/{post_encontrado['autor']}/" class="btn">Mais posts deste autor →</a>
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)

def autor(request, nome):
    """Página com posts de um autor específico"""
    posts_autor = [post for post in POSTS_BLOG if post['autor'] == nome]
    
    if not posts_autor:
        return HttpResponse(f"""
        <div style="text-align: center; padding: 50px;">
            <h1>Autor não encontrado</h1>
            <p>O autor "{nome}" não possui posts no blog.</p>
            <p><a href="/blog/" style="color: #667eea;">← Voltar para o blog</a></p>
        </div>
        """, status=404)
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Posts de {nome} - Blog</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                background-color: #f8f9fa;
                max-width: 1000px;
                margin: 0 auto;
                padding: 20px;
            }}
            .autor-header {{
                background: white;
                padding: 2rem;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                margin-bottom: 2rem;
                text-align: center;
            }}
            .autor-header h1 {{
                color: #2c3e50;
                font-size: 2rem;
                margin-bottom: 0.5rem;
            }}
            .stats {{
                color: #666;
                font-size: 1.1rem;
            }}
            .posts-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 1.5rem;
            }}
            .post-card {{
                background: white;
                border-radius: 10px;
                padding: 1.5rem;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                transition: transform 0.3s ease;
            }}
            .post-card:hover {{
                transform: translateY(-3px);
            }}
            .post-card h2 {{
                color: #2c3e50;
                margin-bottom: 1rem;
                font-size: 1.2rem;
            }}
            .post-meta {{
                display: flex;
                justify-content: space-between;
                color: #666;
                font-size: 0.9rem;
                margin-bottom: 1rem;
            }}
            .categoria {{
                background: #e9ecef;
                padding: 0.2rem 0.6rem;
                border-radius: 15px;
                font-size: 0.8rem;
            }}
            .ler-mais {{
                display: inline-block;
                background: #667eea;
                color: white;
                padding: 0.5rem 1rem;
                text-decoration: none;
                border-radius: 5px;
                font-size: 0.9rem;
            }}
            .voltar {{
                display: inline-block;
                margin-top: 2rem;
                padding: 0.8rem 1.5rem;
                background: #6c757d;
                color: white;
                text-decoration: none;
                border-radius: 5px;
            }}
        </style>
    </head>
    <body>
        <div class="autor-header">
            <h1>👤 {nome}</h1>
            <div class="stats">
                <strong>{len(posts_autor)}</strong> posts publicados
            </div>
        </div>
        
        <div class="posts-grid">
    """
    
    for post in sorted(posts_autor, key=lambda x: x['data_publicacao'], reverse=True):
        html += f"""
            <div class="post-card">
                <h2>{post['titulo']}</h2>
                <div class="post-meta">
                    <span>📅 {post['data_publicacao']}</span>
                    <span class="categoria">{post['categoria']}</span>
                </div>
                <p style="color: #555; margin-bottom: 1rem; font-size: 0.95rem;">{post['resumo']}</p>
                <a href="/blog/post/{post['ano']}/{post['slug']}/" class="ler-mais">Ler post completo →</a>
            </div>
        """
    
    html += f"""
        </div>
        
        <div style="text-align: center; margin-top: 2rem;">
            <a href="/blog/" class="voltar">← Voltar para todos os posts</a>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)