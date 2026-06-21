from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from apps.core.pagination import paginate_queryset
from apps.letters.models import Letter
from apps.letters.forms import LetterCreateForm
from apps.letters.services.letter_service import LetterService


@login_required
def search_letters_view(request):

    from apps.letters.search import build_search_query
    from apps.letters.selectors import search_letters

    query = build_search_query(request.GET)

    qs = search_letters(query)

    page = request.GET.get("page", 1)

    pagination = paginate_queryset(qs, page)

    return render(
        request,
        "letters/search.html",
        {
            "letters": pagination["items"],
            "pagination": pagination,
        },
    )


@login_required
def create_letter_view(request):

    if request.method == "POST":

        form = LetterCreateForm(request.POST)

        if form.is_valid():

            letter = LetterService.create_letter(
                subject=form.cleaned_data["subject"],
                body=form.cleaned_data["body"],
                creator_position=request.current_position,
                sender_position=form.cleaned_data["sender_position"],
                actor_user=request.user,
            )

            return redirect("letters:detail", letter.id)

    else:
        form = LetterCreateForm()

    return render(
        request,
        "letters/create.html",
        {
            "form": form,
        },
    )


@login_required
def letter_detail_view(request, letter_id):

    letter = get_object_or_404(
        Letter.objects.select_related(
            "creator_position",
            "sender_position",
        ),
        id=letter_id,
    )

    return render(
        request,
        "letters/detail.html",
        {
            "letter": letter
        },
    )

@login_required
def refer_letter_view(request, letter_id):
    letter = get_object_or_404(Letter, id=letter_id)

    if request.method == "POST":
        # اینجا بعداً سرویس ReferralService صدا زده می‌شود
        # مثال:
        # ReferralService.refer_letter(
        #     letter=letter,
        #     from_position=request.user.active_position,
        #     to_position_id=request.POST.get("to_position"),
        #     note=request.POST.get("note"),
        # )

        return redirect("letters:detail", letter_id=letter.id)

    context = {
        "letter": letter,
    }

    return render(
        request,
        "letters/refer.html",
        context,
    )