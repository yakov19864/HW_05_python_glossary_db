from django.shortcuts import render, redirect
from .models import Topic, Term
from .storage import validate_term_fields, validate_topic_name


def terms_list(request):
    terms = Term.objects.select_related("topic").all()
    return render(request, "terms_list.html", {"terms": terms})


def topics_add(request):
    ctx = {"name_value": "", "errors": []}
    if request.method == "POST":
        name_raw = request.POST.get("name", "")
        errors = validate_topic_name(name_raw)
        if errors:
            ctx["errors"] = errors
            ctx["name_value"] = name_raw
            return render(request, "topics_add.html", ctx)
        Topic.objects.create(name=name_raw.strip())
        return redirect("terms_list")
    return render(request, "topics_add.html", ctx)


def terms_add(request):
    topics = Topic.objects.all()
    ctx = {
        "term_value": "",
        "definition_value": "",
        "topic_id_value": "",
        "errors": [],
        "topics": topics,
    }

    if request.method == "POST":
        term_raw = request.POST.get("term", "")
        def_raw = request.POST.get("definition", "")
        topic_id_raw = request.POST.get("topic_id", "")

        errors = validate_term_fields(term_raw, def_raw)

        topic = None
        try:
            topic_id = int(topic_id_raw)
            if topic_id > 0:
                topic = Topic.objects.filter(id=topic_id).first()
        except (ValueError, TypeError):
            pass
        if topic is None:
            errors.append("Выбранная тема не существует или не указана")

        if errors:
            ctx["errors"] = errors
            ctx["term_value"] = term_raw
            ctx["definition_value"] = def_raw
            ctx["topic_id_value"] = topic_id_raw
            return render(request, "terms_add.html", ctx)

        Term.objects.create(
            term=term_raw.strip(),
            definition=def_raw.strip(),
            topic=topic,
        )
        return redirect("terms_list")

    return render(request, "terms_add.html", ctx)


def stats(request):
    topics = Topic.objects.all()
    total_terms = Term.objects.count()
    return render(request, "stats.html", {
        "topics": topics,
        "total_terms": total_terms,
    })
