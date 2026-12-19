"""Seed demo collections and products so a fresh database is not empty.

These are placeholder listings for development and demos. They can be
edited or deleted from the Django admin once real products exist.
"""
from decimal import Decimal

from django.db import migrations
from django.utils import timezone


COLLECTIONS = ["Fashion", "Electronics", "Home & Living", "Beauty"]

# (slug, title, description, price in PKR, inventory, collection)
PRODUCTS = [
    ("premium-cotton-kurta", "Premium Cotton Kurta",
     "Breathable premium cotton kurta with a clean tailored fit, made for everyday wear in Pakistan's weather.",
     "3499.00", 40, "Fashion"),
    ("classic-denim-jacket", "Classic Denim Jacket",
     "Timeless denim jacket with sturdy stitching and a comfortable regular fit for all seasons.",
     "5499.00", 25, "Fashion"),
    ("running-sneakers", "Running Sneakers",
     "Lightweight running sneakers with cushioned soles for daily walks, gym sessions and long days on your feet.",
     "6999.00", 30, "Fashion"),
    ("wireless-earbuds-pro", "Wireless Earbuds Pro",
     "Bluetooth wireless earbuds with deep bass, clear calls and a compact charging case with long battery backup.",
     "4499.00", 60, "Electronics"),
    ("smart-watch-series-5", "Smart Watch Series 5",
     "Fitness smart watch with heart-rate tracking, sleep monitoring, notifications and a bright always-on display.",
     "8999.00", 20, "Electronics"),
    ("fast-charger-65w", "65W Fast Charger",
     "65W GaN fast charger with USB-C and USB-A ports, charges a phone to 50 percent in around 30 minutes.",
     "2499.00", 80, "Electronics"),
    ("bluetooth-speaker-mini", "Bluetooth Speaker Mini",
     "Portable Bluetooth speaker with punchy sound, splash resistance and up to 12 hours of playtime.",
     "3799.00", 35, "Electronics"),
    ("ceramic-dinner-set", "Ceramic Dinner Set (16 Pieces)",
     "Elegant 16-piece ceramic dinner set, microwave and dishwasher safe, perfect for family dinners and guests.",
     "7999.00", 15, "Home & Living"),
    ("scented-soy-candle", "Scented Soy Candle",
     "Hand-poured soy candle with a calming oud and vanilla scent, burns cleanly for up to 40 hours.",
     "1299.00", 50, "Home & Living"),
    ("cotton-bed-sheet-set", "Cotton Bed Sheet Set",
     "Soft breathable cotton bed sheet set with two pillow covers, king size, in a premium woven finish.",
     "4599.00", 28, "Home & Living"),
    ("vitamin-c-serum", "Vitamin C Face Serum",
     "Brightening vitamin C serum that helps even skin tone and adds a healthy glow with daily use.",
     "1899.00", 70, "Beauty"),
    ("argan-hair-oil", "Argan Hair Oil",
     "Lightweight argan hair oil that reduces frizz, adds shine and keeps hair soft without feeling greasy.",
     "1499.00", 55, "Beauty"),
]


def seed_demo_products(apps, schema_editor):
    Collection = apps.get_model("store", "Collection")
    Product = apps.get_model("store", "Product")

    collections = {}
    for title in COLLECTIONS:
        collection, _ = Collection.objects.get_or_create(title=title)
        collections[title] = collection

    now = timezone.now()
    for slug, title, description, price, inventory, collection_title in PRODUCTS:
        Product.objects.get_or_create(
            slug=slug,
            defaults={
                "title": title,
                "description": description,
                "price": Decimal(price),
                "inventory": inventory,
                "collection": collections[collection_title],
                "last_update": now,
            },
        )


def remove_demo_products(apps, schema_editor):
    Collection = apps.get_model("store", "Collection")
    Product = apps.get_model("store", "Product")

    Product.objects.filter(slug__in=[product[0] for product in PRODUCTS]).delete()
    Collection.objects.filter(
        title__in=COLLECTIONS, product__isnull=True
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("store", "0012_alter_orderitem_order"),
    ]

    operations = [
        migrations.RunPython(seed_demo_products, remove_demo_products),
    ]
