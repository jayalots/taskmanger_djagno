from django.urls import path, include

urlpatterns = [
    path('api/overdue/', include('overdue.urls')),
]