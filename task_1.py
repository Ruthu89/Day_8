import numpy as np

# Set random seed (for same output every time)
np.random.seed(42)

# Create 5x3 array
scores = np.random.randint(50, 101, size=(5, 3))

# Column-wise mean
subject_means = scores.mean(axis=0)

# Broadcasting subtraction
centered_scores = scores - subject_means

# Output
print("Original Scores:\n", scores)
print("\nSubject Means:\n", subject_means)
print("\nCentered Scores:\n", centered_scores)
