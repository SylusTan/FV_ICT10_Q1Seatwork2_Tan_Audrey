from js import document

# String
restaurant_name = "Delicious Bites"
owner_name = "Audrey Tan"
year_established = 2025
popular_item_price = 305.00
has_delivery = True

product_names = ["Bibimbap", "Tteokboki", "Japchae"]

business_hours = {
    "open": "10:30 AM",
    "close": "11:00 PM"
}

menu_prices = {
    "Bibimbap": 305.00,
    "Tteokboki": 220.00,
    "Japchae": 350.00,
    "Hwachae": 245.00,
    "Soju": 135.00
}

common_allergens = ["Gluten" , "Dairy" , "Spices"]
tax_rate = 0.09

document.getElementById("restaurant_name").innerText = restaurant_name
document.getElementById("owner_name").innerText = f"Owner: {owner_name}"
document.getElementById("year_established").innerText = f"Established: {year_established}"

menu_table = ""
for item, price in menu_prices.items():
    menu_table += f"<tr><td>{item}</td><td>{price:.2f}</td></tr>"
document.getElementById("menu_table").innerHTML = menu_table

document.getElementById("business_hours").innerText = f"{business_hours['open']} - {business_hours['close']}"
document.getElementById("delivery").innerText = "Yes" if has_delivery else "No"
document.getElementById("tax_rate").innerText = f"{tax_rate*100:.0f}%"
document.getElementById("allergens").innerText = ", ".join(common_allergens)

