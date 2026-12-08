import pandas as pd

data = {
    "Product": [
        "Bluetooth headphones",
        "Wireless earphones",
        "Cotton T-shirt",
        "Running shoes",
        "Smart watch"
    ],

    "Description": [
        "Headphones for listening to music wirelessly",
        "Earphones with noise cancellation",
        "Comfortable cotton clothes",
        "Shoes for running and exercise",
        "Watch for tracking fitness and health"
    ]
}

df = pd.DataFrame(data)

print(df)

