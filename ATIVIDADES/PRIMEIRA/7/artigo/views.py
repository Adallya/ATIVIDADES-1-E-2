from django.shortcuts import render
from django.http import HttpResponse

def artigo(request, slug):
    artigos = {
        'django-para-iniciantes': {
            'titulo': 'Django para Iniciantes: Guia Completo',
            'conteudo': 'Este é um guia completo para iniciantes no Django...'
        },
        'python-tutorial': {
            'titulo': 'Python Tutorial: Do Básico ao Avançado',
            'conteudo': 'Aprenda Python desde os conceitos básicos...'
        },
        'web-development': {
            'titulo': 'Desenvolvimento Web Moderno',
            'conteudo': 'Explore as tecnologias modernas de desenvolvimento web...'
        }
    }
    
    if slug in artigos:
        artigo = artigos[slug]
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>{artigo['titulo']}</title>
            <style>
                body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
                h1 {{ color: #333; border-bottom: 2px solid #eee; padding-bottom: 10px; }}
                .slug {{ color: #666; font-style: italic; }}
                .conteudo {{ line-height: 1.6; margin-top: 20px; }}
            </style>
        </head>
        <body>
            <h1>{artigo['titulo']}</h1>
            <p class="slug">Slug: {slug}</p>
            <div class="conteudo">
                <p>{artigo['conteudo']}</p>
            </div>
        </body>
        </html>
        """
        return HttpResponse(html)
    else:
        return HttpResponse(f"""
        <h1>Artigo não encontrado</h1>
        <p>O artigo com slug "<strong>{slug}</strong>" não existe.</p>
        <p><a href="/">Voltar para a página inicial</a></p>
        """, status=404)