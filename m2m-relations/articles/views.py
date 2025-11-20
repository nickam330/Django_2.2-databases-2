from django.shortcuts import render

from articles.models import Article, Scope


def articles_list(request):
    ordering = '-published_at'
    template = 'articles/news.html'
    articles = Article.objects.all().order_by(ordering)
    scope = Scope.objects.all()
    context = {
        'object_list': articles,
        'scope': scope
    }

    return render(request, template, context)
