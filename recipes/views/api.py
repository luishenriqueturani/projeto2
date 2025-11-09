
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.status import HTTP_404_NOT_FOUND

from recipes.models import Recipe
from ..serializers import RecipeSerializer

@api_view()
def recipe_list(request):
    recipes = Recipe.objects.get_published()[:10]
    serializer = RecipeSerializer(instance=recipes, many=True)
    return Response(serializer.data)

@api_view()
def recipe_api_detail(request, pk):
    recipe = Recipe.objects.filter(pk=pk).first()
    if recipe:
        serializer = RecipeSerializer(instance=recipe)
        return Response(serializer.data)

    return Response({
        'message': 'não encontrado'
    }, status=HTTP_404_NOT_FOUND)