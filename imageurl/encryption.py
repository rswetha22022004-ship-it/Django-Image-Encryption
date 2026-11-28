from cryptography.fernet import Fernet
from django.conf import settings

def encrypt_image(image_data):
    key = settings.IMAGE_ENCRYPTION_KEY.encode()   

    fernet = Fernet(key)

    encrypted_data=fernet.encrypt(image_data)

    return encrypted_data