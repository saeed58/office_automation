from django.core.paginator import Paginator


def paginate_queryset(qs, page=1, page_size=25):

    paginator = Paginator(qs, page_size)

    page_obj = paginator.get_page(page)

    return {
        "items": list(page_obj.object_list),
        "total": paginator.count,
        "pages": paginator.num_pages,
        "page": page_obj.number,
    }
