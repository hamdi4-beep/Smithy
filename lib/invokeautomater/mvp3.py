import json
import random
import time

import requests
from lib.types import Graph, Batch, PostData
from lib.util import create_lora_node, create_organic_edges, create_organic_data, create_core_metadata, \
    create_organic_nodes

from lib.invokeautomater.prompt import (OptionsList
                                        )
from lib.options.bottom import bottom
from lib.options.brutal import brutal
from lib.options.catholic_clothes import catholic_clothes
from lib.options.collar import collar
from lib.options.color import color
from lib.options.eye_color import eye_color
from lib.options.fuckbuddy import fuckbuddy
from lib.options.hair_color import hair_color
from lib.options.location import location
from lib.options.location_lighting import location_lighting
from lib.options.person import person
from lib.options.priest_actions import priest_actions
from lib.options.race import race
from lib.options.sacreligous_fuck_zones import sacreligous_fuck_zones
from lib.options.situation import situation
from lib.options.skirt import skirt
from lib.options.stockings import stockings
from lib.options.top import top
from loras import lora_list


def get_prompt():
    score_positive = 'score_9, score_8_up, score_7_up'

    selected_location = str(location)
    lighting = OptionsList(*location_lighting[selected_location])
    gangbang = str(OptionsList('gangbang', ''))
    gloryhole = str(OptionsList('gloryhole', ''))

    fucked_by = f"being fucked by {fuckbuddy}"
    sex_block_1 = f'{brutal} sex, cum, semen, ejaculate, penis, {gangbang}, {gloryhole}'
    sex_happening = str(OptionsList(sex_block_1, fucked_by, ''))

    body_hair = str(OptionsList('body hair', ''))
    spreading_pussy = str(OptionsList('spreading pussy', ''))
    yaoi_bara = str(OptionsList('yaoi', 'bara'))
    shy = str(OptionsList('shy', 'bold'))
    facial_hair = str(OptionsList('facial hair', ''))
    glasses = OptionsList('glasses', 'glasses, glasses chain', '')
    chastity = OptionsList(f'{color} chastity cage', 'chastity cage', 'chastity belt', f'{color} chastity belt', '')

    situation_block = f'{sex_happening}, {situation}, {selected_location}, {lighting}'

    # Jordyn Prompts
    generic_prompt = f'{score_positive},eager, slutty, {race} {person} {brutal} sex  cunt , {collar}, makeup, {eye_color} eyes,  {location}, {lighting}, tiny micro skimpy {color} {top} and {color} {bottom}, {stockings}, {color} hair, {chastity}'
    rapehelper_description = f'{score_positive}, posing, brainless, vapid, happy, woman, white latex crop top, short pink hair, blue latex stockings, no panties, cunt, pussy, vagina, '
    rapehelping = f'{rapehelper_description} holding down another woman screaming crying resisting rape punching kicking bruising'
    stacy_description = f'{score_positive},  posing, sexy skimpy tiny micro business suit, {skirt}, heels, stockings, blonde, pink highlights, happy, '
    bikini_bitch_description = f'{score_positive}, posing, sexy skimpy tiny micro bikini dress heels stockings {hair_color} hair {color} highlights, '

    # Thyrsos Prompts
    big_beefy_men_with_pussies = f'{score_positive} beefy sexy man muscular, pussy, trans, {hair_color} hair, {top}, huge pecs, {body_hair}, big ass, handsome, masculine, tall, broad, {spreading_pussy}, {shy}, gay, {yaoi_bara}, {facial_hair}'
    wanton_priest = f'{score_positive} priest, man, religion, religious, church, sexy, black clothing, crucifix, rosary, {glasses}, {chastity}, {catholic_clothes}, {sacreligous_fuck_zones}, {priest_actions}, no underwear, {gloryhole}, '

    negative_prompt = 'score_6, score_5, score_4, pony, gaping, censored, furry, white and black style, comic, panels'

    positive_prompts = [
        big_beefy_men_with_pussies,
        rapehelping,
        generic_prompt,
        rapehelper_description,
        rapehelper_description + situation_block,
        stacy_description,
        stacy_description + situation_block,
        bikini_bitch_description,
        bikini_bitch_description + situation_block,
        big_beefy_men_with_pussies,
        big_beefy_men_with_pussies + situation_block,
        wanton_priest,
        wanton_priest + str(priest_actions),
        wanton_priest + situation_block,

    ]

    positive_prompt = random.choice(positive_prompts)

    return positive_prompt, negative_prompt


if __name__ == "__main__":
    num_images = 500
    for i in range(num_images):
        try:
            positive_prompt, negative_prompt = get_prompt()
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
        except Exception as e:
            print("Unhandled Exception:", e)
