from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Yarn, Category

def yarn_list(request):
    # НАЧИНАЕМ С БАЗОВОГО ЗАПРОСА
    queryset = Yarn.objects.filter(in_stock=True).order_by('id')

    # Переменные для отображения выбранной категории
    selected_category_name = None
    selected_category_slug = None

    # Поиск по названию
    q = request.GET.get('q')
    if q:
        queryset = queryset.filter(name__icontains=q)

    # Фильтр по категории
    category_slug = request.GET.get('category')
    if category_slug:
        selected_category_slug = category_slug
        try:
            category = Category.objects.get(slug=category_slug)
            selected_category_name = category.name
            queryset = queryset.filter(category=category)
        except Category.DoesNotExist:
            pass

    # Фильтр по составу
    composition = request.GET.get('composition')
    if composition:
        queryset = queryset.filter(composition=composition)

    # Пагинация
    paginator = Paginator(queryset, 12)
    page_number = request.GET.get('page')
    yarns = paginator.get_page(page_number)

    # Получаем все категории для отображения
    categories = Category.objects.all()

    return render(request, 'catalog/yarn_list.html', {
        'yarns': yarns,
        'categories': categories,
        'selected_category_name': selected_category_name,
        'selected_category_slug': selected_category_slug,  # ← для кнопки сброса
    })


def yarn_detail(request, pk):
    yarn = get_object_or_404(Yarn, pk=pk)
    related_yarns = Yarn.objects.filter(
        category=yarn.category,
        in_stock=True
    ).exclude(pk=pk)[:4]
    return render(request, 'catalog/yarn_detail.html', {
        'yarn': yarn,
        'related_yarns': related_yarns,
    })