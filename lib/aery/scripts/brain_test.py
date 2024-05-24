import random

import matplotlib.pyplot as plt

from lib.tools.standard import *

# Generate 10,000 random integers between 1 and 100
friendsters = [friendster for friendster in
               FriendsterVendor(make_path_exist(relative_project_temp_path(), 'friendsters'))]
random.shuffle(friendsters)
friendster = friendsters[0]
random_numbers = []
seed_strings = [
    "Have a terrific day!",
    "You're amazing!",
    "Keep up the good work!",
    "Always be kind",
    "Smile like sunshine",
    "Believe in yourself",
    "Chase your dreams",
    "You're doing great",
    "Spread love always",
    "Positivity is key",
    "You're unstoppable",
    "Never stop exploring",
    "Embrace the journey",
    "Live, laugh, love"
]
for i, seed in tqdm(enumerate(seed_strings)):
    friendster.listen(f"{i}:{seed}")
    # print(len(friendster.brain.psi_banana))

for i in tqdm(range(10_000)):
    random_numbers.append(friendsters[0].brain.randint(1, 10_000))

# Create histogram
plt.hist(random_numbers, bins=200, edgecolor='black')

# Add title and labels
plt.title(f'Histogram of 10,000 Random Integers From {chaos_helper.name}')
plt.xlabel('Value')
plt.ylabel('Frequency')

# Show the histogram
plt.show()
