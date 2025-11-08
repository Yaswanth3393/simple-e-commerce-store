#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Product
import requests
from django.core.files.base import ContentFile

def download_missing_images():
    # Get all products that don't have images
    products_without_images = Product.objects.filter(image='')

    # Image URLs for new products (23-50)
    image_urls = {
        # Electronics (23-30)
        23: 'https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=400',  # Gaming Monitor
        24: 'https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=400',  # Wireless Earbuds
        25: 'https://images.unsplash.com/photo-1600003268939-98873a8cc3b5?w=400',  # External SSD
        26: 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=400',  # Smart TV
        27: 'https://images.unsplash.com/photo-1609592806580-06c68715e4e0?w=400',  # Power Bank
        28: 'https://images.unsplash.com/photo-1622979135225-d2ba269cf1ac?w=400',  # VR Headset
        29: 'https://images.unsplash.com/photo-1473968512647-3e447244af8f?w=400',  # Drone
        30: 'https://images.unsplash.com/photo-1544117519-31a4b719223d?w=400',  # Smart Watch

        # Clothing (31-38)
        31: 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400',  # Running Shoes
        32: 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400',  # Winter Coat
        33: 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400',  # Designer Jeans
        34: 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400',  # Casual Shirt
        35: 'https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=400',  # Summer Dress
        36: 'https://images.unsplash.com/photo-1544966503-7cc5ac882d5f?w=400',  # Leather Boots
        37: 'https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=400',  # Baseball Cap
        38: 'https://images.unsplash.com/photo-1562887537-0fe338cf23c?w=400',  # Swimwear

        # Books (39-42)
        39: 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400',  # Python Programming Guide
        40: 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400',  # Data Science Handbook
        41: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',  # Web Development Manual
        42: 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400',  # Business Strategy Book

        # Home & Kitchen (43-46)
        43: 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=400',  # Air Fryer
        44: 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400',  # Robot Vacuum
        45: 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400',  # Coffee Machine
        46: 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',  # Kitchen Scale

        # Sports & Fitness (47-50)
        47: 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',  # Treadmill
        48: 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=400',  # Dumbbell Set
        49: 'https://images.unsplash.com/photo-1594736797933-d0401ba2fe65?w=400',  # Yoga Block Set
        50: 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',  # Resistance Bands
    }

    downloaded_count = 0
    failed_count = 0

    for product in products_without_images:
        url = image_urls.get(product.id)
        if url:
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    filename = f"{product.id}_{product.name.lower().replace(' ', '_')}.jpg"
                    product.image.save(filename, ContentFile(response.content), save=True)
                    print(f"Downloaded image for {product.name}")
                    downloaded_count += 1
                else:
                    print(f"Failed to download for {product.name}: HTTP {response.status_code}")
                    failed_count += 1
            except Exception as e:
                print(f"Error downloading for {product.name}: {e}")
                failed_count += 1
        else:
            print(f"No URL configured for {product.name} (ID: {product.id})")
            failed_count += 1

    print(f"\nDownload Summary:")
    print(f"Successfully downloaded: {downloaded_count}")
    print(f"Failed: {failed_count}")
    print(f"Total products processed: {len(products_without_images)}")

if __name__ == '__main__':
    download_missing_images()
