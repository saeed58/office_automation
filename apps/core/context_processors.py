def current_position(request):
    return {
        "current_position": getattr(request, "current_position", None)
    }
