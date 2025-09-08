from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.

#print(products[9])
#{'name': 'Noise-Cancelling Headphones', 'tags': ['tech', 'quiet', 'comfortable']}

# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.

customer_preferences = []
response = ""
while response != "N":
    print("Input a preference:")
    preference = input()
    # Add the customer preference to the list
    customer_preferences.append(preference)
    response = input("Do you want to add another preference? (Y/N): ").upper()


# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.

converted_preferences = set(customer_preferences)

# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []
for product in products:
    converted_products.append({
        "name": product["name"],
        "tags": set(product['tags'])
    })

# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    matching_tags = product_tags.intersection(customer_tags)
    return len(matching_tags)
    #pass

# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    recommendations = []
    for product in products:
        matches = count_matches(product["tags"], customer_tags)
        recommendations.append({
            "name": product["name"],
            "matches": matches
    })
    recommendations.sort(key=lambda x: x["matches"], reverse=True) #referenced AI for this as I am not familiar with lambda
    return recommendations
   # pass

# TODO: Step 7 - Call your function and print the results

recommend_products = recommend_products(converted_products, converted_preferences)
print(f'{product['name']} matches({product['matches']})')

# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# 2. How might this code change if you had 1000+ products?
'''
For the product recommendation system, I used several loops to go through the lists,
intersection to match words in sets, and a sorting algorithm based on keys.
I used sets because sets have no duplicates and therfore emliminate duplicate entries and
it allows the tags to be compared at a faster rate, sorting was done using a lamdba
function that I recently learned about when I ran into trouble finding a method to sort. The
approach ensures the most relevant/matched results show first. I used append multiple times 
as well as a set converted to account for the lists needed to be sets.
 
If the code is needing to work for 1000+ products, the current design would 
work because of its simple nature. However, the code could run into other issues 
that require more optimizations, for instance when there are duplicates in the products
or no matches at all. The set-based approach ensures that the matching algorithm remains
efficient even with a large product catalog, as set operations typically have better time
complexity compared to equivalent list operations.
'''