import json
import random
import time

import requests
from lib.types import Graph, Batch, PostData
from lib.util import create_lora_node, create_organic_edges, create_organic_data, create_core_metadata, \
    create_organic_nodes

from lib.options.bottom import bottom
from lib.options.brutal import brutal
from lib.options.collar import collar
from lib.options.color import color
from lib.options.eye_color import eye_color
from lib.options.location import location
from lib.options.makeup_descriptions import makeup_descriptions
from lib.options.pose import pose
from lib.options.race import race
from lib.options.situation import situation
from lib.options.stockings import stockings
from lib.options.top import top
from loras import lora_list

score_positive = 'score_9, score_8_up, score_7_up'
makeup = f'{makeup_descriptions} makeup'

positive_prompt = f'{score_positive},eager, slutty, {race} woman {brutal} sex while {situation} cunt {pose}, {collar}, {makeup}, {eye_color} eyes,  {location}, tiny micro skimpy {color} {top} and {color} {bottom}, {stockings}, {color} hair'
negative_prompt = 'score_6, score_5, score_4, pony, gaping, censored, furry, white and black style, comic, panels'

if __name__ == "__main__":
    num_images = 5000
    for i in range(num_images):
        seed = random.randint(1, 9999999999)
        core_metadata = create_core_metadata(negative_prompt=negative_prompt)
        organic_data = create_organic_data(seed, positive_prompt)
        organic_nodes = create_organic_nodes(core_metadata=core_metadata, negative_prompt=negative_prompt,
                                             positive_prompt=positive_prompt, seed=seed)
        lora_nodes = []  # Create a new list of LoRa nodes for each image
        num_loras = random.randint(1, 4)
        new_node = create_lora_node('add-detail-xl', random.uniform(0, 2))
        lora_nodes.append(new_node)
        for _ in range(num_loras):
            lora_name = random.choice(lora_list)
            new_node = create_lora_node(lora_name, random.uniform(-0.2, 1.2))
            lora_nodes.append(new_node)
        organic_nodes += lora_nodes  # Append the new LoRa node directly to organic_nodes
        organic_edges = create_organic_edges([x.id for x in lora_nodes])  # Pass only the current image's LoRa nodes

        graph = Graph('sdxl_text_to_image_graph', organic_nodes, organic_edges)
        batch = Batch(organic_data, graph, runs=1)
        synthetic_post_data = PostData(batch, prepend=False)
        # Send synthetic_post_data to the server or process it further

        with open('var/mvp2.json', 'w') as f:
            json.dump(synthetic_post_data.json, f, indent=2)

        url = 'http://192.168.1.121:9090/api/v1/queue/default/enqueue_batch'
        response = requests.post(url, json=synthetic_post_data.json)
        print(response.status_code, num_loras)
        time.sleep(1)
