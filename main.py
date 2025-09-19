from pyscript import display, Element

# Basic Info
restaurant_name = "Bistro Sta Chiara"
owner = "Chef Lorenzo Romano"
year_since = 2025

# Availability
delivery = True
dine_in = True
take_out = True

# Business Hours
business_hours = ("10:00 AM", "11:00 PM")

# Menu with Prices (20 Italian items)
menu = {
    "Spaghetti alla Carbonara": 229.50,
    "Fettuccine Alfredo": 210.00,
    "Lasagna al Forno": 245.75,
    "Penne Arrabbiata": 189.00,
    "Risotto alla Milanese": 275.25,
    "Pizza Margherita": 320.00,
    "Pizza Quattro Formaggi": 345.50,
    "Pizza Prosciutto e Funghi": 310.00,
    "Calzone Napoletano": 295.00,
    "Bruschetta al Pomodoro": 125.00,
    "Garlic Focaccia": 105.50,
    "Caprese Salad": 170.00,
    "Insalata di Rucola": 160.25,
    "Minestrone Soup": 140.00,
    "Tiramisu": 180.75,
    "Cannoli Siciliani": 190.00,
    "Panna Cotta": 165.00,
    "Espresso": 95.00,
    "Cappuccino": 130.50,
    "Limoncello": 185.00
}

# Common Allergens
common_allergens = {"gluten", "dairy", "nuts", "eggs"}

# Header Section (updates existing text)
display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since {year_since}", target="since")

# Generate menu dynamically
table_html = ""
for item, price in menu.items():
    table_html += f"""
        <tr>
            <td>{item}</td>
            <td class='price'>₱{price:,.2f}</td>
        </tr>
    """

# Insert menu table rows into <tbody>
Element("menuBody").element.innerHTML = table_html

# Business hours
display(f"Open from {business_hours[11:00 AM]} - {business_hours[10:00 PM]}", target="openingHours")

# Order types
order_status = []
if delivery:
    order_status.append("🚚 Delivery Available")
if dine_in:
    order_status.append("🍽️ Dine-In Available")
if take_out:
    order_status.append("🥡 Takeout Available")

display(" | ".join(order_status), target="orderType")

# Allergens
display(f"⚠️ Common Allergens: {', '.join(common_allergens)}", target="allergens")
