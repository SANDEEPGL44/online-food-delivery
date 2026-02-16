import os
import django

# --------------------------
# Setup Django environment
# --------------------------
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodproject.settings')
django.setup()

from core.models import Restaurant, MenuItem

# --------------------------
# Helper function to add restaurant and menu items
# --------------------------
def create_restaurant(name, description, location, cuisine, rating, price_range, is_veg, delivery_time, popularity, image_path, menu_items):
    restaurant, created = Restaurant.objects.get_or_create(
        name=name,
        defaults={
            "description": description,
            "location": location,
            "cuisine": cuisine,
            "rating": rating,
            "price_range": price_range,
            "is_veg": is_veg,
            "delivery_time": delivery_time,
            "popularity": popularity,
        }
    )
    
    # Set image if provided
    if image_path and os.path.exists(image_path):
        from django.core.files import File
        with open(image_path, 'rb') as f:
            restaurant.image.save(os.path.basename(image_path), File(f), save=True)
    
    # Add menu items
    for item in menu_items:
        menu_item, _ = MenuItem.objects.get_or_create(
            restaurant=restaurant,
            name=item['name'],
            defaults={
                "price": item['price'],
                "is_veg": item['is_veg'],
            }
        )
        # Set image if provided
        if 'image_path' in item and item['image_path'] and os.path.exists(item['image_path']):
            with open(item['image_path'], 'rb') as f:
                menu_item.image.save(os.path.basename(item['image_path']), File(f), save=True)
    
    print(f"Restaurant '{restaurant.name}' added with {len(menu_items)} menu items.")

# --------------------------
# Sample Data
# --------------------------
restaurants_data = [
    {
        "name": "Pizza Hut",
        "description": "Famous pizza chain with Italian specialties.",
        "location": "Mysore",
        "cuisine": "Italian",
        "rating": 4.5,
        "price_range": "$$",
        "is_veg": False,
        "delivery_time": 40,
        "popularity": 100,
        "image_path": "media/sample_restaurants/pizzahut.jpg",
        "menu_items": [
            {"name": "Margherita Pizza", "price": 299.00, "is_veg": True, "image_path": "media/sample_foods/margherita.jpg"},
            {"name": "Pepperoni Pizza", "price": 399.00, "is_veg": False, "image_path": "media/sample_foods/pepperoni.jpg"},
        ],
    },
    {
        "name": "Domino's Pizza",
        "description": "Quick delivery and variety of pizzas.",
        "location": "Mysore",
        "cuisine": "Italian",
        "rating": 4.2,
        "price_range": "$$",
        "is_veg": False,
        "delivery_time": 35,
        "popularity": 95,
        "image_path": "media/sample_restaurants/dominos.jpg",
        "menu_items": [
            {"name": "Veggie Supreme", "price": 279.00, "is_veg": True, "image_path": "media/sample_foods/veggie.jpg"},
            {"name": "Chicken Dominator", "price": 399.00, "is_veg": False, "image_path": "media/sample_foods/chickendominator.jpg"},
        ],
    },
    {
        "name": "Burger King",
        "description": "Flame-grilled burgers and fast food.",
        "location": "Mysore",
        "cuisine": "American",
        "rating": 4.0,
        "price_range": "$",
        "is_veg": False,
        "delivery_time": 30,
        "popularity": 120,
        "image_path": "media/sample_restaurants/burgerking.jpg",
        "menu_items": [
            {"name": "Whopper", "price": 199.00, "is_veg": False, "image_path": "media/sample_foods/whopper.jpg"},
            {"name": "Veggie Burger", "price": 149.00, "is_veg": True, "image_path": "media/sample_foods/veggieburger.jpg"},
        ],
    },
]

# --------------------------
# Create sample restaurants
# --------------------------
for r in restaurants_data:
    create_restaurant(**r)

print("\n✅ Sample data added successfully!")
