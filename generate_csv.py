import pandas as pd
import numpy as np

# Number of users/events
n = 500

# Generate synthetic user events
data = {
    'user_id': np.random.randint(1, 50, n),
    'page_name': np.random.choice(['Home', 'Product', 'Checkout'], n),
    'event_type': np.random.choice(['click', 'scroll', 'hover'], n),
    'click_x': np.random.randint(0, 1000, n),
    'click_y': np.random.randint(0, 800, n),
    'scroll_depth': np.random.randint(0, 100, n),
    'time_on_section': np.random.randint(1, 120, n),
    'conversion': np.random.choice([0, 1], n, p=[0.8, 0.2])
}

df = pd.DataFrame(data)
df.to_csv("C:\\Users\\Dell\\heatmap_project\\synthetic_events.csv", index=False)

print("CSV created successfully!")
