import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Filme


def filme_para_dict(filme):
    return {
        "id": filme.id,
        "titulo": filme.titulo,
        "diretor": filme.diretor,
        "ano": filme.ano,
        "assistido": filme.assistido,
    }


def ler_json(request):
    """Lê o corpo da requisição. Devolve o dicionário ou None se for inválido."""
    try:
        dados = json.loads(request.body)
    except json.JSONDecodeError:
        return None
    if not isinstance(dados, dict):
        return None
    return dados


def converter_ano(valor):
    """Converte o ano para inteiro. Devolve None se não for um número."""
    try:
        return int(valor)
    except (ValueError, TypeError):
        return None


@csrf_exempt
def filmes(request):
    if request.method == "GET":
        lista = []
        for filme in Filme.objects.all().order_by("titulo"):
            lista.append(filme_para_dict(filme))
        return JsonResponse({"filmes": lista})

    if request.method == "POST":
        dados = ler_json(request)
        if dados is None:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["titulo", "diretor", "ano"]:
            if not dados.get(campo):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )

        ano = converter_ano(dados["ano"])
        if ano is None:
            return JsonResponse(
                {"erro": "O campo ano deve ser um número inteiro."}, status=400
            )

        filme = Filme.objects.create(
            titulo=dados["titulo"],
            diretor=dados["diretor"],
            ano=ano,
            assistido=bool(dados.get("assistido", False)),
        )
        return JsonResponse(filme_para_dict(filme), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def filme_detalhe(request, id):
    try:
        filme = Filme.objects.get(id=id)
    except Filme.DoesNotExist:
        return JsonResponse({"erro": "Filme não encontrado."}, status=404)

    if request.method == "GET":
        return JsonResponse(filme_para_dict(filme))

    if request.method == "PUT":
        dados = ler_json(request)
        if dados is None:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        # Campos de texto e ano, se enviados, não podem ficar vazios.
        for campo in ["titulo", "diretor", "ano"]:
            if campo in dados and not dados[campo]:
                return JsonResponse(
                    {"erro": f"O campo {campo} não pode ficar vazio."}, status=400
                )

        ano = filme.ano
        if "ano" in dados:
            ano = converter_ano(dados["ano"])
            if ano is None:
                return JsonResponse(
                    {"erro": "O campo ano deve ser um número inteiro."}, status=400
                )

        filme.titulo = dados.get("titulo", filme.titulo)
        filme.diretor = dados.get("diretor", filme.diretor)
        filme.ano = ano
        filme.assistido = bool(dados.get("assistido", filme.assistido))
        filme.save()
        return JsonResponse(filme_para_dict(filme))

    if request.method == "DELETE":
        filme.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "filmes/index.html")
