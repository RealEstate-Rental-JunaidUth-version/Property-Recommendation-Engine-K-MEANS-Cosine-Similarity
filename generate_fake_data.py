import pandas as pd
import numpy as np
import os

# Configuration
NUM_PROPERTIES = 100
OUTPUT_PATH = '/home/junaid_uth/projects/RealEstateRental/Property-Recommendation-Engine-K-MEANS-Cosine-Similarity/model/data/properties_data.csv'

# Data generation
np.random.seed(42)

property_types = ['APARTMENT', 'HOUSE', 'VILLA', 'STUDIO']
rental_types = ['MONTHLY', 'DAILY']

data = {
    'Property_ID': [f'prop_{i}' for i in range(NUM_PROPERTIES)],
    'rentAmount': np.random.randint(500, 5000, size=NUM_PROPERTIES),
    'Total_Rooms': np.random.randint(1, 6, size=NUM_PROPERTIES),
    'SqM': np.random.randint(20, 300, size=NUM_PROPERTIES),
    'latitude': np.random.uniform(33.0, 36.0, size=NUM_PROPERTIES),
    'longitude': np.random.uniform(-7.0, -5.0, size=NUM_PROPERTIES),
    'propertyType': np.random.choice(property_types, size=NUM_PROPERTIES),
    'rentalType': np.random.choice(rental_types, size=NUM_PROPERTIES)
}

df = pd.DataFrame(data)

# Ensure directory exists
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

# Save to CSV
df.to_csv(OUTPUT_PATH, index=False)
print(f"Generated {NUM_PROPERTIES} fake properties and saved to {OUTPUT_PATH}")
