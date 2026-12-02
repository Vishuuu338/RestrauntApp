from django.shortcuts import render


def home(request):
    menu_items = [
        {'name': 'Paneer Tikka Platter', 'description': 'Grilled cottage cheese marinated in spices.', 'price': 'Rs. 260', 'image': 'restaurant/images/food_1.svg'},
        {'name': 'Crispy Garlic Prawns', 'description': 'Pan-tossed prawns with roasted garlic and herbs.', 'price': 'Rs. 340', 'image': 'restaurant/images/food_2.svg'},
        {'name': 'Tomato Basil Soup', 'description': 'Slow-simmered tomato soup with fresh basil.', 'price': 'Rs. 180', 'image': 'restaurant/images/food_3.svg'},
        {'name': 'Butter Chicken Masala', 'description': 'Tandoori chicken in a rich tomato butter gravy.', 'price': 'Rs. 360', 'image': 'restaurant/images/food_4.svg'},
        {'name': 'Hyderabadi Chicken Biryani', 'description': 'Fragrant basmati rice cooked with spiced chicken.', 'price': 'Rs. 380', 'image': 'restaurant/images/food_5.svg'},
        {'name': 'Paneer Butter Masala', 'description': 'Soft paneer cubes in creamy tomato cashew gravy.', 'price': 'Rs. 310', 'image': 'restaurant/images/food_6.svg'},
        {'name': 'Grilled Herb Salmon', 'description': 'Seared salmon fillet with lemon butter sauce.', 'price': 'Rs. 520', 'image': 'restaurant/images/food_7.svg'},
        {'name': 'Garlic Butter Naan', 'description': 'Warm clay-oven flatbread with garlic butter.', 'price': 'Rs. 120', 'image': 'restaurant/images/food_8.svg'},
        {'name': 'Mushroom Truffle Pasta', 'description': 'Creamy fettuccine pasta with sauteed mushrooms.', 'price': 'Rs. 330', 'image': 'restaurant/images/food_9.svg'},
        {'name': 'Margherita Pizza', 'description': 'Thin crust pizza with tomato, cheese, and basil.', 'price': 'Rs. 290', 'image': 'restaurant/images/food_10.svg'},
        {'name': 'Gulab Jamun & Ice Cream', 'description': 'Warm milk dumplings served with vanilla ice cream.', 'price': 'Rs. 160', 'image': 'restaurant/images/food_11.svg'},
        {'name': 'Chocolate Lava Cake', 'description': 'Warm dark chocolate cake with molten center.', 'price': 'Rs. 210', 'image': 'restaurant/images/food_12.svg'},
    ]

    staff_members = [
        {'name': 'Arjun Menon', 'designation': 'Head Chef', 'bio': 'Leads kitchen operations and seasonal menus.', 'photo': 'restaurant/images/staff_1.svg'},
        {'name': 'Priya Nair', 'designation': 'General Manager', 'bio': 'Oversees dining service and quality standards.', 'photo': 'restaurant/images/staff_2.svg'},
        {'name': 'Vikram Rao', 'designation': 'Sous Chef', 'bio': 'Specializes in tandoor grills and starters.', 'photo': 'restaurant/images/staff_3.svg'},
        {'name': 'Meera Krishnan', 'designation': 'Pastry Chef', 'bio': 'Prepares artisan breads and desserts daily.', 'photo': 'restaurant/images/staff_4.svg'},
        {'name': 'Karthik Subramanian', 'designation': 'Operations Manager', 'bio': 'Handles sourcing, inventory, and finance.', 'photo': 'restaurant/images/staff_5.svg'},
        {'name': 'Ananya Sharma', 'designation': 'Guest Relations Lead', 'bio': 'Manages reservations and guest hospitality.', 'photo': 'restaurant/images/staff_6.svg'},
    ]

    return render(request, 'restaurant/home.html', {
        'menu_items': menu_items,
        'staff_members': staff_members,
    })
