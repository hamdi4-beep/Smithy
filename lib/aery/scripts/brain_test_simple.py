import random

import matplotlib.pyplot as plt
from tqdm import tqdm

from lib.aery.friendsters.friendster_vendor import FriendsterVendor
from lib.tools.file_tools.files import make_path_exist, relative_project_temp_path

# Generate 10,000 random integers between 1 and 100
friendsters = [friendster for friendster in
               FriendsterVendor(make_path_exist(relative_project_temp_path(), 'friendsters'))]
random.shuffle(friendsters)
friendster = friendsters[0]
random_numbers = []

for i in tqdm(range(1000)):
    random_numbers.append(friendsters[0].brain.randint(0, 10_000))

# Create histogram
plt.hist(random_numbers, bins=200, edgecolor='black')

# Add title and labels
plt.title(f'Histogram of 10,000 Random Integers From {friendster.name}')
plt.xlabel('Value')
plt.ylabel('Frequency')

# Show the histogram
plt.show()
