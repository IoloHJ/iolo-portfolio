from django.urls import path

from . import views


urlpatterns = [

    # Main pages

    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("experience/", views.experience, name="experience"),
    path("skills/", views.skills, name="skills"),
    path("contact/", views.contact, name="contact"),

    # Projects

    path("projects/", views.project_list, name="project_list"),

    path(
        "projects/kpi-reporting/",
        views.project_kpi,
        name="project_kpi",
    ),

    path(
        "projects/sharepoint-sync/",
        views.project_sharepoint,
        name="project_sharepoint",
    ),

    path(
        "projects/asset-management/",
        views.project_assets,
        name="project_assets",
    ),

    path(
        "projects/ga4/",
        views.project_ga4,
        name="project_ga4",
    ),

    path(
        "projects/dpd-api/",
        views.project_dpd,
        name="project_dpd",
    ),

    path(
        "projects/ring-fire-tv/",
        views.project_ring,
        name="project_ring",
    ),

    path(
        "projects/sql/",
        views.project_sql,
        name="project_sql",
    ),

    path(
        "projects/docker/",
        views.project_docker,
        name="project_docker",
    ),
]