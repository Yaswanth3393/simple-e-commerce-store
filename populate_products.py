import os
import django
from decimal import Decimal

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Product

def create_additional_products():
    """Add more products to the database"""

    additional_products = [
        # Electronics (23-30)
        {
            'name': 'Gaming Monitor',
            'description': '27-inch 144Hz gaming monitor with 1ms response time, perfect for competitive gaming and professional work.',
            'price': Decimal('25000.00'),
            'category': 'electronics',
        },
        {
            'name': 'Wireless Earbuds',
            'description': 'Premium wireless earbuds with active noise cancellation, 8-hour battery life, and crystal clear sound quality.',
            'price': Decimal('8000.00'),
            'category': 'electronics',
        },
        {
            'name': 'External SSD',
            'description': '1TB portable SSD with USB 3.1, lightning-fast transfer speeds up to 1050MB/s for data backup and storage.',
            'price': Decimal('12000.00'),
            'category': 'electronics',
        },
        {
            'name': 'Smart TV',
            'description': '55-inch 4K UHD Smart TV with Android OS, built-in streaming apps, and voice control capabilities.',
            'price': Decimal('45000.00'),
            'category': 'electronics',
        },
        {
            'name': 'Power Bank',
            'description': '20000mAh portable power bank with fast charging, multiple USB ports, and LED battery indicator.',
            'price': Decimal('2500.00'),
            'category': 'electronics',
        },
        {
            'name': 'VR Headset',
            'description': 'Virtual reality headset compatible with PC and mobile, immersive 360-degree experience for gaming and entertainment.',
            'price': Decimal('15000.00'),
            'category': 'electronics',
        },
        {
            'name': 'Drone',
            'description': '4K camera drone with GPS stabilization, 30-minute flight time, and easy-to-use mobile app control.',
            'price': Decimal('35000.00'),
            'category': 'electronics',
        },
        {
            'name': 'Smart Watch',
            'description': 'Fitness tracking smartwatch with heart rate monitor, GPS, and 7-day battery life for health monitoring.',
            'price': Decimal('18000.00'),
            'category': 'electronics',
        },

        # Clothing (31-38)
        {
            'name': 'Running Shoes',
            'description': 'Lightweight running shoes with advanced cushioning technology, breathable mesh upper, and durable rubber outsole.',
            'price': Decimal('6500.00'),
            'category': 'clothing',
        },
        {
            'name': 'Winter Coat',
            'description': 'Warm wool-blend winter coat with water-resistant finish, multiple pockets, and elegant design for cold weather.',
            'price': Decimal('8500.00'),
            'category': 'clothing',
        },
        {
            'name': 'Designer Jeans',
            'description': 'Premium slim-fit jeans made from high-quality denim, comfortable stretch fabric, and modern styling.',
            'price': Decimal('5500.00'),
            'category': 'clothing',
        },
        {
            'name': 'Casual Shirt',
            'description': 'Cotton casual shirt with button-down collar, available in multiple colors, perfect for office or casual wear.',
            'price': Decimal('2200.00'),
            'category': 'clothing',
        },
        {
            'name': 'Summer Dress',
            'description': 'Light and airy summer dress made from breathable fabric, floral print, and comfortable fit for warm weather.',
            'price': Decimal('3200.00'),
            'category': 'clothing',
        },
        {
            'name': 'Leather Boots',
            'description': 'Genuine leather boots with waterproof treatment, ankle support, and versatile design for any occasion.',
            'price': Decimal('7200.00'),
            'category': 'clothing',
        },
        {
            'name': 'Baseball Cap',
            'description': 'Adjustable baseball cap with UV protection, moisture-wicking fabric, and classic design for outdoor activities.',
            'price': Decimal('800.00'),
            'category': 'clothing',
        },
        {
            'name': 'Swimwear',
            'description': 'High-quality swimwear with chlorine-resistant fabric, comfortable fit, and quick-drying properties for pool or beach.',
            'price': Decimal('1800.00'),
            'category': 'clothing',
        },

        # Books (39-42)
        {
            'name': 'Python Programming Guide',
            'description': 'Comprehensive guide to Python programming with practical examples, exercises, and real-world applications.',
            'price': Decimal('1800.00'),
            'category': 'books',
        },
        {
            'name': 'Data Science Handbook',
            'description': 'Complete handbook covering machine learning, statistics, and data analysis techniques with Python and R.',
            'price': Decimal('2500.00'),
            'category': 'books',
        },
        {
            'name': 'Web Development Manual',
            'description': 'Step-by-step guide to modern web development including HTML, CSS, JavaScript, and popular frameworks.',
            'price': Decimal('2200.00'),
            'category': 'books',
        },
        {
            'name': 'Business Strategy Book',
            'description': 'Essential business strategy concepts, case studies, and practical frameworks for entrepreneurs and managers.',
            'price': Decimal('1600.00'),
            'category': 'books',
        },

        # Home & Kitchen (43-46)
        {
            'name': 'Air Fryer',
            'description': 'Healthy cooking air fryer with 5.5-quart capacity, digital controls, and multiple cooking presets for oil-free frying.',
            'price': Decimal('8500.00'),
            'category': 'home',
        },
        {
            'name': 'Robot Vacuum',
            'description': 'Smart robot vacuum with mapping technology, app control, and automatic charging for effortless home cleaning.',
            'price': Decimal('28000.00'),
            'category': 'home',
        },
        {
            'name': 'Coffee Machine',
            'description': 'Programmable coffee machine with grinder, thermal carafe, and multiple brew strength options for perfect coffee.',
            'price': Decimal('15000.00'),
            'category': 'home',
        },
        {
            'name': 'Kitchen Scale',
            'description': 'Digital kitchen scale with tare function, multiple units, and sleek design for precise cooking measurements.',
            'price': Decimal('1200.00'),
            'category': 'home',
        },

        # Sports & Fitness (47-50)
        {
            'name': 'Treadmill',
            'description': 'Electric treadmill with incline adjustment, heart rate monitoring, and multiple workout programs for home fitness.',
            'price': Decimal('45000.00'),
            'category': 'sports',
        },
        {
            'name': 'Dumbbell Set',
            'description': 'Adjustable dumbbell set with weight range from 5-50 lbs, perfect for strength training and muscle building.',
            'price': Decimal('12000.00'),
            'category': 'sports',
        },
        {
            'name': 'Yoga Block Set',
            'description': 'High-density foam yoga blocks with non-slip surface, ideal for improving alignment and deepening stretches.',
            'price': Decimal('800.00'),
            'category': 'sports',
        },
        {
            'name': 'Resistance Bands',
            'description': 'Set of resistance bands with different strength levels, perfect for home workouts and rehabilitation exercises.',
            'price': Decimal('1500.00'),
            'category': 'sports',
        },
    ]

    products_created = 0
    for product_data in additional_products:
        # Check if product already exists
        if not Product.objects.filter(name=product_data['name']).exists():
            Product.objects.create(**product_data)
            products_created += 1
            print(f"Created product: {product_data['name']}")
        else:
            print(f"Product already exists: {product_data['name']}")

    print(f"\nTotal products created: {products_created}")
    print(f"Total products in database: {Product.objects.count()}")

if __name__ == '__main__':
    create_additional_products()
