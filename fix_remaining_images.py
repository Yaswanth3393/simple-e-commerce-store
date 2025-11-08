#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Product
import requests
from django.core.files.base import ContentFile

# Use alternative URLs for the remaining products
fixes = {
    27: 'https://images.unsplash.com/photo-1586953208448-b95a79798f07?w=400',  # Power Bank alternative
    38: 'https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=400',  # Swimwear alternative
    49: 'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=400',  # Yoga Block Set alternative
}

for product_id, url in fixes.items():
    product = Product.objects.get(id=product_id)
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        filename = f'{product.id}_{product.name.lower().replace(" ", "_")}.jpg'
        product.image.save(filename, ContentFile(response.content), save=True)
        print(f'Fixed image for {product.name}')
    else:
        print(f'Failed for {product.name}: {response.status_code}')

print('Remaining without images:', Product.objects.filter(image='').count())
