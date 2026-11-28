import os     ##  file path create panna
import uuid   ##unique file name create panna uuid
import mimetypes  ##image type identify panna like jpg,png

from cryptography.fernet import Fernet
from django.conf import settings
from django.http import HttpResponse   ## decrypt panna img data http reponse mulama broswer ku send panna

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Labour
from .serializer import LabourSerializer  ##database la erukka data va json formet ku convert panna


@api_view(['POST'])
def create_labour(request):

    pic_file = request.FILES.get('pic')

    if not pic_file:
        return Response({"error": "Please upload an image"}, status=400)

    image_bytes = pic_file.read()  ## img file binary bytes format la read pannum

    cipher = Fernet(settings.IMAGE_ENCRYPTION_KEY.encode())
    encrypted_image = cipher.encrypt(image_bytes)

    media_folder = settings.MEDIA_ROOT   ## img store panra server folder location
    os.makedirs(media_folder, exist_ok=True)   ##os.makedirs---folder ellana create pannum

    extension = os.path.splitext(pic_file.name)[1]
    filename = f"{uuid.uuid4()}{extension}.enc"  ##encrpted file nu idendify panrura extension

    file_path = os.path.join(media_folder, filename)

    with open(file_path, 'wb') as f:   ## write binary mode
        f.write(encrypted_image)

    data = request.data.copy()
    data['pic'] = filename

##serializer validation

### name,age,pic la age mattu missing but pic upload agiruku so database la save 
###agathu but server la img erukkum so unwanted file atha prevent panna

    serializer = LabourSerializer(data=data)

    if serializer.is_valid():
        serializer.save()

        return Response({
            "message": "Image encrypted successfully",
            "data": serializer.data
        }, status=201)    ##image encrypt panni data base la save paniyachu

    if os.path.exists(file_path):
        os.remove(file_path)

    return Response(serializer.errors, status=400)


@api_view(['GET'])
def get_labour(request):

    serializer = LabourSerializer(
        Labour.objects.all(),
        many=True     ## multiple records retrive panum pothu many=true
    )

    return Response(serializer.data)

## encrpted img ja decrypt panni original img ja return paanra function
@api_view(['GET'])
def view_labour_image(request, pk):   ##pk--labour database la record ID ex: 1--kumar

    try:
        labour = Labour.objects.get(pk=pk)

        file_path = os.path.join(settings.MEDIA_ROOT, labour.pic)

        if not os.path.exists(file_path):
            return Response({"error": "File not found"}, status=404)

        with open(file_path, 'rb') as f:   ##read binary mode
            encrypted_image = f.read()   ## encrpted file data va read pannum

        cipher = Fernet(settings.IMAGE_ENCRYPTION_KEY.encode())  ## here encrypt pannumpothu kudutha key yum decrypt pannum pothu kudukura key same ma erukanum
        decrypted_image = cipher.decrypt(encrypted_image)

        extension = os.path.splitext(
            labour.pic.replace('.enc', '')
        )[1].lower()

        content_type = mimetypes.guess_type(
            'image' + extension   # img + jpg
        )[0] or 'application/octet-stream'

        return HttpResponse(
            decrypted_image,
            content_type=content_type
        )
###error handling

    except Labour.DoesNotExist:
        return Response({"error": "Labour not found"}, status=404)
###database la labour record ellaina 404 return pannum
    except Exception as e:
        return Response({"error": str(e)}, status=400)