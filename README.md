# Spice & Ember Kitchen
# EX05 Restaurant Website
## Date: 02-12-2026

## AIM:
To design and develop a simple, responsive restaurant website (**Spice & Ember Kitchen**) using Django, custom HTML, and internal CSS (Flexbox) without any external libraries or frameworks.

## COLOR SCHEME:
- **Primary (Header, Footer, Headings):** Deep Forest Green (`#1B4332`) and Dark Pine Nav (`#143326`)
- **Accent (Borders, Highlights, Prices, Designations):** Warm Golden Amber (`#D4A373`) and Earthy Terracotta (`#9C6644`)
- **Background:** Soft Warm Cream (`#FAF7F2`)
- **Card Surface:** Pure White (`#FFFFFF`)
- **Body Text:** Charcoal (`#2B2D42`)

## DESIGN STEPS:
### Step 1:
Create the Django project `ex5` and the `restaurant` application.

### Step 2:
Register `restaurant` in `ex5/settings.py` and route the root URL in `ex5/urls.py` to `restaurant/urls.py`.

### Step 3:
Define the `home` view in `restaurant/views.py` with 12 food items and 6 administration staff members.

### Step 4:
Create the single-page template `restaurant/templates/restaurant/home.html` with internal `<style>` CSS using Flexbox and smooth-scrolling navigation (`#home`, `#menu`, `#administration`, `#contact`).

### Step 5:
Add local SVG assets (`banner.svg`, `food_1.svg`–`food_12.svg`, `staff_1.svg`–`staff_6.svg`) under `restaurant/static/restaurant/images/`.

### Step 6:
Include the restaurant banner, 12 menu items, 6 administration members with photos and designations, contact address/phone/e-mail, and developer name in the footer.

### Step 7:
Run `python manage.py migrate`, `python manage.py check`, and `python manage.py runserver` to verify the website at `http://127.0.0.1:8000/`.

## PROGRAM:
- Project configuration: `ex5/settings.py`, `ex5/urls.py`
- App views & routing: `restaurant/views.py`, `restaurant/urls.py`
- Template & internal CSS: `restaurant/templates/restaurant/home.html`
- Static images: `restaurant/static/restaurant/images/`

## RESULT:
The restaurant website (**Spice & Ember Kitchen**) with four navigation sections (`HOME`, `MENU`, `ADMINISTRATION`, `CONTACT US`), 12 food items, 6 administration members, contact details, custom color scheme, and footer attribution is implemented and executed successfully.
