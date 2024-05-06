import os

import matplotlib.pyplot as plt

from lib.tools.standard import *


def load_log_file_and_generate_plot():
    path = os.path.join(relative_project_temp_path(), 'luck')
    files = os.listdir(path)
    audio_data = []
    for filename in files:
        if os.path.isdir(os.path.join(path, filename)):
            continue
        with open(os.path.join(path, filename), 'r') as f:
            audio_data += [int(line.strip()) for line in f]  # Read all data into a list
    audio_data = [x for x in chaos_helper.samples(audio_data, num_samples=1024)]
    dimensions = (chaos_helper.randint(0, 100), chaos_helper.randint(0, 100))
    fig, ax = plt.subplots(figsize=dimensions, dpi=300)  # Adjust figure size and resolution here

    ax.scatter(range(len(audio_data)), audio_data, label="audio data")  # Use scatter plot here
    ax.set_yscale('log')  # Set y-axis to logarithmic scale
    ax.legend()
    fig_directory = make_path_exist(relative_project_temp_path(), 'posters', 'eventual')
    current_time = datetime.datetime.now().strftime(not_isoformat)
    fig_filename = f'Speech-{brain_id}-{current_time}.png'
    fig_filepath = os.path.join(fig_directory, fig_filename)
    plt.savefig(fig_filepath, format='png', bbox_inches='tight', dpi=300)
    print(f'Saved figure to {fig_filepath}')
    plt.close()


num_experiments = 12
for i in range(num_experiments):
    load_log_file_and_generate_plot()
