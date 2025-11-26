import pandas as pd
import numpy as np
import time

np.random.seed(29)
size = 500_000  
df = pd.DataFrame({
    "age": np.random.randint(18, 60, size),
    "city": np.random.choice(["NY", "LA", "Chicago"], size)
})

# query()
start = time.time()
result_query = df.query("city == 'NY'")
end = time.time()
print(f"Query() заняло: {end-start:.4f} секунд")
print(result_query.head())  # показываем первые строки для наглядности

# mask
start = time.time()
result_mask = df[df['city'] == 'NY']
end = time.time()
print(f"Mask заняло: {end-start:.4f} секунд")
print(result_mask.head())  # первые строки

# Python loop
start = time.time()
result_loop = [row for _, row in df.iterrows() if row['city'] == 'NY']
end = time.time()
print(f"Python loop заняло: {end-start:.4f} секунд")
print(result_loop[:5])  # первые 5 элементов
