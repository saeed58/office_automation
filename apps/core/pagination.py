from django.core.paginator import Paginator


def paginate_queryset(queryset, page=1, page_size=25):
    """
    Standard pagination helper used across the project.
    """

    paginator = Paginator(queryset, page_size)

    page_obj = paginator.get_page(page)

    return {
        "page_obj": page_obj,
        "items": list(page_obj.object_list),
        "page": page_obj.number,
        "pages": paginator.num_pages,
        "total": paginator.count,
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
    }
