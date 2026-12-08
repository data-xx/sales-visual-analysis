from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


# Custom error page
handler404 = "portfolio.views.custom_404"


urlpatterns = [

    # Django administration
    path("admin/", admin.site.urls),

    # Main portfolio application
    path("", include("portfolio.urls")),

]


# Serve uploaded media files during development only
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
