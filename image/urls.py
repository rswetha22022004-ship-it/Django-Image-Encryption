from django.urls import path
from .views import create_labour, get_labour,view_labour_image

urlpatterns = [
    path('create/', create_labour, name='create_labour'),
    path('list/', get_labour, name='get_labour'),
    path('view-image/<int:pk>/',view_labour_image,name='view_labour_image'),
]

##view_labour_img: encrypt img ah decrypt panni display 
##pk-primary key