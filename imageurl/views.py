from django.shortcuts import render

# Create your views here.
import os
from django.conf import settings
from django.http import JsonResponse
from rest_framework.decorators import api_view
from .models import ImageData
from .encryption import encrypt_image
from cryptography.fernet import Fernet
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.conf import settings
from cryptography.fernet import Fernet
from .models import ImageData


@api_view(['POST'])
def upload_image(request):

    employee_name = request.data.get('name')
    image = request.FILES.get('pic')

    if not image:
        return JsonResponse({"error": "Image not found"}, status=400)

    image_data = image.read()
    encrypted_data = encrypt_image(image_data)

    file_name = image.name + '.enc'

    folder_path = os.path.join(settings.MEDIA_ROOT, 'encrypted_images')
    os.makedirs(folder_path, exist_ok=True)

    file_path = os.path.join(folder_path, file_name)

    with open(file_path, 'wb') as f:
        f.write(encrypted_data)

    image_obj = ImageData.objects.create(
        employee_name=employee_name,
        image='encrypted_images/' + file_name
    )

    image_url = request.build_absolute_uri(
        f'/api/image/{image_obj.id}/'
    )

    return JsonResponse({
        "message": "Image encrypted successfully",
        "image_url": image_url
    }, status=201)

@api_view(['GET'])
def view_image(request, pk):

    # Get image record from database
    image_obj = get_object_or_404(ImageData, id=pk)

    # Get encrypted file path
    file_path = image_obj.image.path

    # Read encrypted image
    with open(file_path, 'rb') as f:
        encrypted_data = f.read()

    # Get existing encryption key
    key = settings.IMAGE_ENCRYPTION_KEY.encode()
    # Create Fernet object
    cipher = Fernet(key)

    # Decrypt image
    decrypted_data = cipher.decrypt(encrypted_data)

    # Return decrypted image directly to browser
    return HttpResponse(
        decrypted_data,
        content_type='image/jpeg'
    )

##encrption to deccryption
def view_decrypted_image(request, pk):

    data = get_object_or_404(ImageData, pk=pk)

    encrypted_file = data.image.path

    with open(encrypted_file, 'rb') as file:
        encrypted_data = file.read()

    key = settings.IMAGE_ENCRYPTION_KEY.encode()
    fernet = Fernet(key)

    decrypted_data = fernet.decrypt(encrypted_data)

    return HttpResponse(
        decrypted_data,
        content_type='image/jpeg'
    )