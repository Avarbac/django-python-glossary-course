from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_safe

from .models import Term, Topic
from .validation import validate_term_text


@require_safe
def term_list(request):
    terms = Term.objects.select_related("topic").order_by("id")
    return render(request, "glossary/term_list.html", {"terms": terms})


@require_http_methods(["GET", "POST"])
def add_topic(request):
    name = ""
    error = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        if not name:
            error = "Введите название темы."
        elif len(name) > 80:
            error = "Название темы должно содержать не более 80 символов."
        else:
            Topic.objects.create(name=name)
            return redirect("term_list")

    return render(request, "glossary/topic_form.html", {"name": name, "error": error})


@require_http_methods(["GET", "POST"])
def add_term(request):
    topics = Topic.objects.all().order_by("id")
    term = definition = selected_topic_id = ""
    errors = {}

    if request.method == "POST":
        term, definition, errors = validate_term_text(
            request.POST.get("term", ""), request.POST.get("definition", "")
        )
        try:
            topic_id = int(request.POST.get("topic_id", ""))
        except ValueError:
            topic_id = 0

        topic = None
        if topic_id > 0:
            topic = topics.filter(pk=topic_id).first()
            if topic is None:
                errors["topic_id"] = "Такой темы нет. Выберите тему из списка."
        else:
            errors["topic_id"] = "Выберите тему из списка."

        if not errors:
            Term.objects.create(term=term, definition=definition, topic=topic)
            return redirect("term_list")

        if topic is not None:
            selected_topic_id = topic.pk

    return render(
        request,
        "glossary/term_form.html",
        {
            "topics": topics,
            "term": term,
            "definition": definition,
            "selected_topic_id": selected_topic_id,
            "errors": errors,
        },
    )


@require_safe
def stats(request):
    topics = Topic.objects.all().order_by("id")
    terms = Term.objects.all()
    topic_stats = [
        (topic, terms.filter(topic=topic).count())
        for topic in topics
    ]
    return render(
        request,
        "glossary/stats.html",
        {
            "topic_count": topics.count(),
            "term_count": terms.count(),
            "topic_stats": topic_stats,
        },
    )
