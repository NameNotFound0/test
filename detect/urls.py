from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
	path('', views.index, name='index'),
	path('upload/', views.upload, name='upload'),
	path('uploadk/', views.uploadk, name='uploadk'),
	path('result/', views.result, name='result'),
	path('resultk/', views.resultk, name='resultk'),
]

if settings.DEBUG:
	urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)