def current_position(request):
    """
    Inject current position into templates.
    """

    return {
        "current_position": getattr(request, "current_position", None)
    }
