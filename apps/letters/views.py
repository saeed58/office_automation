from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from apps.core.pagination import paginate_queryset
from apps.letters.selectors import build_search_query, search_letters
from apps.letters.serializers import serialize_letters


@login_required
def search_letters_view(request):

    query = build_search_query(request.GET)

    qs = search_letters(query)

    page = request.GET.get("page", 1)
    page_size = request.GET.get("page_size", 25)

    paginated = paginate_queryset(
        qs,
        page=page,
        page_size=page_size,
    )

    data = {
        "results": serialize_letters(paginated["items"]),
        "total": paginated["total"],
        "pages": paginated["pages"],
        "page": paginated["page"],
    }

    return JsonResponse(data, safe=False)
