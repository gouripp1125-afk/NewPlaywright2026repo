#How to Remove Specific Key and How to Remove All Keys
info={
    "Camel":"Camel is ship of desrt",
    "Lotus":"Lotus is a National Flower of India",
    "Mango":"Mango is king of All Fruits",
    "Peacock":"Peacock is a national bird of India"
}
print(info)
# How to Remove  a Specific key
info.pop("Mango")
print(info)
# Remove a All Key
info.clear()
print(info)