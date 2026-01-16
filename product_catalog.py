from product_data import products

# TODO: Step 1 - Print out the products to see the data that you are working with.
print("Sample product data (first 3):")
for p in products[:3]:
    print(p)


# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input().strip().lower()

    # Add the customer preference to the list
    if preference != "":
        customer_preferences.append(preference)

    response = input("Do you want to add another preference? (Y/N): ").upper()


# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_tags = set(customer_preferences)


# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []
for product in products:
    converted_products.append({
        "name": product.get("name", "Unnamed Product"),
        "tags": set(product.get("tags", []))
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
    return len(product_tags.intersection(customer_tags))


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
        if matches > 0:
            recommendations.append((product["name"], matches))

    # Sort: most matches first, then name A-Z
    recommendations.sort(key=lambda x: (-x[1], x[0]))
    return recommendations


# TODO: Step 7 - Call your function and print the results
results = recommend_products(converted_products, customer_tags)

print("\nRecommended Products:\n")
if len(results) == 0:
    print("No products matched your preferences.")
else:
    for name, match_count in results:
        print(f"- {name} ({match_count} match(es))")


# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# 2. How might this code change if you had 1000+ products?
"""
DESIGN MEMO (200–300 words)

1) Core operations used (and why):
This program uses loops, set conversion, and set intersection to recommend products. I collected user inputs in a
list (customer_preferences) because lists are simple for gathering repeated inputs in order. After input collection,
I converted the list into a set (customer_tags) to eliminate duplicates and to enable efficient comparisons. Each
product’s tags are also converted into a set when building converted_products. The key matching operation is set
intersection: product_tags.intersection(customer_tags). The size of that intersection (using len()) gives the number
of matching tags for each product. I loop through every product, compute a match count, and keep only products with
at least one match. Finally, I sort the recommendations by match count (descending) and then by product name
(ascending) so the most relevant products appear first.

2) If there were 1,000+ products:
The overall approach would stay the same, but performance and organization would matter more. A good improvement is
to preprocess the catalog once (store tag sets ahead of time) so tags are not repeatedly converted. If customers
request recommendations frequently, I could build an index mapping each tag to the products that contain it, which
would reduce how many products need to be checked for each search. I could also limit output to the top N results
and avoid sorting the entire list if only a small number of recommendations is needed.
"""
