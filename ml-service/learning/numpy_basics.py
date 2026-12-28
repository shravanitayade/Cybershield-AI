import numpy as np

# url_lengths = np.array([25, 42, 18, 70, 55])

# print("URL lengths:", url_lengths)
# print("Total URLs:", len(url_lengths))
# print("Average URL length:", np.mean(url_lengths))
# print("Maximum URL length:", np.max(url_lengths))
# print("Minimum URL length:", np.min(url_lengths))

# adjusted_lengths = url_lengths + 5
# print(adjusted_lengths)
# print("Array shape:", url_lengths.shape)
# print("Number of dimensions:", url_lengths.ndim)

features = np.array([
    [25, 2],
    [42, 4],
    [18, 1]
])

print(features.shape)