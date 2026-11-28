from django.urls import path
from.views import upload_image,view_image,view_decrypted_image

urlpatterns=[
    path('upload/',upload_image,name='upload_image'),
    path('image/<int:pk>/',view_image,name='view_image'),
    path('view/<int:pk>/', view_decrypted_image, name='view_decrypted_image'),
]