from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls

from search import views as search_views
from user_group_management.views import (
    GroupProfileListView,
    GroupMembersView,
    RemoveMemberView,
)
from home import views as home_views  # ✅ add this for signup/login views

urlpatterns = [
    # --- Django Admin ---
    path("django-admin/", admin.site.urls),

    # --- Wagtail Admin + Documents ---
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),

    # --- Authentication (Login, Logout, Password Reset) ---
    path("accounts/", include("django.contrib.auth.urls")),
    path("signup/", home_views.signup_view, name="signup"),  # ✅ signup route

    # --- Custom User Group Management ---
    path("group/", GroupProfileListView.as_view(), name="group_list"),
    path("group/<int:group_id>/", GroupMembersView.as_view(), name="group_members"),
    path(
        "group/<int:group_id>/remove_member/<int:user_id>/",
        RemoveMemberView.as_view(),
        name="remove_member",
    ),

    # --- Search ---
    path("search/", search_views.search, name="search"),

    # --- Wagtail Page Serving (MUST BE LAST) ---
    path("", include(wagtail_urls)),
]

# --- Static + Media Serving (only during development) ---
if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
