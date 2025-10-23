from django.shortcuts import render
from django.http import JsonResponse
from .models import FocoIncendio

def mapa_view(request):
    """
    Renderiza a página HTML principal que contém o mapa.
    """
    # Lista de estados para o dropdown
    # Usamos distinct() e values_list() para uma query eficiente
    estados = FocoIncendio.objects.order_by('estado').values_list('estado', flat=True).distinct()
    context = {
        'estados': list(estados)
    }
    return render(request, 'incendios/mapa.html', context)


def focos_incendio_api(request):
    """
    Esta é a API que o nosso JavaScript vai chamar.
    Ela retorna os focos de incêndio como JSON.
    """
    # Pega o parâmetro 'estado' da URL (ex: /api/focos/?estado=BAHIA)
    estado_query = request.GET.get('estado', None)
    
    # Filtra primeiro por "Brasil" para garantir que mostramos apenas dados nacionais
    # Isso otimiza a query principal
    focos_query = FocoIncendio.objects.filter(pais="Brasil")

    if not estado_query:
        # Se 'estado' estiver vazio (ex: "Todos os Estados"), 
        # retorna TODOS os focos do Brasil.
        # ATENÇÃO: Isso pode ser MUITO lento e consumir muita memória
        # se houver milhões de registros.
        focos = focos_query.values(
            'latitude', 
            'longitude', 
            'municipio', 
            'data_hora'
        )
    else:
        # Se um estado específico foi solicitado, filtra por ele
        focos = focos_query.filter(estado=estado_query).values(
            'latitude', 
            'longitude', 
            'municipio', 
            'data_hora'
        )
    
    # Converte o QuerySet para uma lista
    data = list(focos)
    
    # Retorna os dados como JSON
    return JsonResponse({'focos': data})

