from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path, re_path
from django.views.static import serve

from blog.sitemaps import PostSitemap
from myproject.auth_views import ThrottledTokenObtainPairView, ThrottledTokenRefreshView
from myproject.health import health
from myproject.spa import spa_index

sitemaps = {"posts": PostSitemap}

urlpatterns = [
    path("healthz/", health, name="healthz"),
    path("api/health/", health, name="api-health"),
    path("admin/", admin.site.urls),
    path("api/", include("blog.api_urls")),
    path("api/token/", ThrottledTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", ThrottledTokenRefreshView.as_view(), name="token_refresh"),
    path("api-auth/", include("rest_framework.urls")),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]

if settings.SERVE_MEDIA:
    urlpatterns += [
        re_path(
            r"^media/(?P<path>.*)$",
            serve,
            {"document_root": settings.MEDIA_ROOT},
        ),
    ]

if settings.SERVE_SPA:
    # React SPA at site root; API/admin/media/health stay above.
    urlpatterns += [
        re_path(
            r"^(?!api/|admin/|media/|static/|sitemap\.xml|healthz/).*$",
            spa_index,
            name="spa",
        ),
    ]
else:
    urlpatterns += [
        path("", include("blog.urls")),
    ]
