import pandas as pd

# Creating a Dataframe

data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "Gender": ["Female", "Male", "Male", "Male"],
    "City": ["New York", "LA", "Chicago", "Houston"],
}
df = pd.DataFrame(data)

print(df)


# Creating another Dataframe
new_data = {
    "Product": ["Laptop", "Phone", "Tablet", "Smartwatch"],
    "Price": [1200, 800, 500, 300],
    "Brand": ["Dell", "Apple", "Samsung", "Fitbit"],
    "InStock": [True, False, True, True],
}
new_df = pd.DataFrame(new_data)

print("\nNew Dataframe:")
print(new_df)
