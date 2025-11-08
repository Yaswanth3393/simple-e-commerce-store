#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Product
import requests
from django.core.files.base import ContentFile

fixes = {
    25: 'https://images.unsplash.com/photo-1625842268584-8f3296236761?w=400',
    27: 'https://images.unsplash.com/photo-1609592806580-06c68715e4e0?w=400',
    36: 'https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=400',
    38: 'https://images.unsplash.com/photo-1562887537-0fe338cf23c?w=400',
    49: 'https://images.unsplash.com/photo-1594736797933-d0401ba2fe65?w=400',
}

for product_id, url in fixes.items():
    product = Product.objects.get(id=product_id)
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        filename = f'{product.id}_{product.name.lower().replace(" ", "_")}.jpg'
        product.image.save(filename, ContentFile(response.content), save=True)
        print(f'Fixed image for {product.name}')
    else:
        print(f'Failed for {product.name}')

print('Remaining without images:', Product.objects.filter(image='').count())
