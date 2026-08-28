from django.shortcuts import render

from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def about(request):
    return render(request, "about.html")


def experience(request):
    return render(request, "experience.html")


def skills(request):
    return render(request, "skills.html")


def contact(request):
    return render(request, "contact.html")


def project_list(request):
    return render(request, "projects/index.html")


def project_kpi(request):
    return render(request, "projects/kpi.html")


def project_sharepoint(request):
    return render(request, "projects/sharepoint.html")


def project_assets(request):
    return render(request, "projects/assets.html")


def project_ga4(request):
    return render(request, "projects/ga4.html")


def project_dpd(request):
    return render(request, "projects/dpd.html")


def project_ring(request):
    return render(request, "projects/ring.html")


def project_sql(request):
    return render(request, "projects/sql.html")


def project_docker(request):
    return render(request, "projects/docker.html")