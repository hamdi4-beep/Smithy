import datetime
import os
import json
import seaborn
import matplotlib.pyplot as plt
from collections import defaultdict, Counter
from lib.aery.brainiac.vendor import BrainVendor
from lib.tools.standard import *

vendor = BrainVendor(os.path.join(project_tmp_dir, 'brains'))
num_samples = 100
num_brains = 25
report_file = os.path.join(project_tmp_dir, 'rock_star_report.json')


def rock_star(is_true=None):
    if is_true:
        return "I'm a rock star!"
    else:
        return "Not a rock star today"


def generate_report():
    stats = defaultdict(Counter)
    for brain in chaos_helper.samples(vendor.brains, num_brains):
        for i in range(num_samples):
            result = rock_star(brain.choice([True, False]))
            stats[brain.name][result] += 1
    new_report = {brain: {k: v for k, v in count.items()} for brain, count in stats.items()}

    # Append the new report to an existing file if one exists
    if os.path.exists(report_file):
        with open(report_file, 'r+') as f:
            data = json.load(f)
            data['reports'].append(new_report)
            f.seek(0)
            json.dump(data, f, indent=4)
    else:
        with open(report_file, 'w') as f:
            json.dump({'reports': [new_report]}, f, indent=4)
    return new_report


def plot_graph():
    with open(report_file, 'r') as f:
        data = json.load(f)

    brain_cumulative = defaultdict(list)
    for report in data['reports']:
        for brain, results in report.items():
            prev_cumulative = brain_cumulative[brain][-1] if brain_cumulative[brain] else 0
            rock_star = results.get("I'm a rock star!", 0)
            not_rock_star = results.get("Not a rock star today", 0)
            brain_cumulative[brain].append(prev_cumulative + rock_star - not_rock_star)

    for brain, cumulative in brain_cumulative.items():
        plt.plot(cumulative, label=brain)

    plt.xlabel('Runs')
    plt.ylabel('Cumulative Postive Minus Negative Self Esteem Statements')
    plt.legend(loc='upper left')
    plt.savefig(os.path.join(project_tmp_dir, f'SelF-Esteem-Report-{datetime.datetime.now().second}.png'))
    plt.show()


if __name__ == '__main__':
    for i in tqdm(range(1000)):
        report = generate_report()
    plot_graph()