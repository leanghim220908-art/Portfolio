from django.shortcuts import render


def home(request):
    context = {
        "brand_name": "IT.PORTFOLIO",
        "name": "LEANGHIM",
        "role": "IT Student • Year 2, Semester 2",
        "about": (
            "Year 2, Semester 2 Information Technology student building practical "
            "full-stack web applications with Python, Django, JavaScript, and SQLite."
        ),
        "stats": [
            {"value": "Year 2 • Sem 2", "label": "IT Student"},
            {"value": "2+", "label": "Projects Built"},
            {"value": "Django & JS", "label": "Core Stack"},
        ],
    }
    return render(request, "portfolio.html", context)