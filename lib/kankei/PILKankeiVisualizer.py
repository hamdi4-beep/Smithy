import random

import numpy as np
from PIL import Image, ImageDraw

from lib.kankei.KankeiVisualizer import KankeiVisualizer


class PILKankeiVisualizer(KankeiVisualizer):
    def __init__(self, kankei_instance, image_directory):
        super().__init__(kankei_instance, image_directory)

    def visualize_network(self, graph=None, n=0):
        if graph is None:
            graph = self.kankei.network

        # Determine image size based on node positions
        min_x = min(data['position']['x'] for _, data in graph.nodes(data=True))
        max_x = max(data['position']['x'] for _, data in graph.nodes(data=True))
        min_y = min(data['position']['y'] for _, data in graph.nodes(data=True))
        max_y = max(data['position']['y'] for _, data in graph.nodes(data=True))
        min_z = min(data['position']['z'] for _, data in graph.nodes(data=True))
        max_z = max(data['position']['z'] for _, data in graph.nodes(data=True))
        image_width = max_x - min_x + 100
        image_height = max_y - min_y + 100

        # Create a white image
        image = Image.new("RGB", (image_width, image_height), "white")
        draw = ImageDraw.Draw(image)

        # Draw nodes
        for node, data in graph.nodes(data=True):
            current_position = data['particle'].position.to_numpy()
            x = current_position[0] + image_width // 2
            y = current_position[1] + image_height // 2
            z = current_position[2]
            color = data['color']
            self.draw_node(draw, x, y, color, z)

        # Save image
        file_number = str(n).zfill(4)
        image.save(f"{self.image_directory}/network_poster_{file_number}.png", format='PNG')
        image.close()

    def draw_node(self, draw, x, y, color, z):
        # Adjust radius based on the absolute value of z-coordinate and clamp it between reasonable values
        radius = np.clip(abs(z), -50, 50)
        # Convert RGB color to hexadecimal
        hex_color = self.rgb_to_hex(color)
        draw.ellipse([(x - radius, y - radius), (x + radius, y + radius)], fill=hex_color)

    def rgb_to_hex(self, rgb):
        # Convert RGB color tuple to hexadecimal string
        r, g, b = rgb
        return '#{0:02x}{1:02x}{2:02x}'.format(int(r * 255), int(g * 255), int(b * 255))

    def sample_and_visualize_subgraph(self, sample_size=10, experiment_number=0):
        random.seed(42)

        if len(self.kankei.network.nodes()) > sample_size:
            sampled_nodes = random.sample(list(self.kankei.network.nodes()), sample_size)
            subgraph = self.kankei.network.subgraph(sampled_nodes).copy()

            image_width = 4000
            image_height = 2250

            # Create a white image
            image = Image.new("RGB", (image_width, image_height), "white")
            draw = ImageDraw.Draw(image)

            # Draw nodes
            for node, data in subgraph.nodes(data=True):
                current_position = data['particle'].position.to_numpy()
                x = current_position[0] + image_width // 2
                y = current_position[1] + image_height // 2
                z = current_position[2]
                color = data['color']
                self.draw_node(draw, x, y, color, z)

            # Save image
            file_number = str(experiment_number).zfill(4)
            image.save(f"{self.image_directory}/subgraph_{file_number}.png", format='PNG')
            image.close()
        else:
            print("Not enough nodes to sample from.")
