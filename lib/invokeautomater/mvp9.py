import random

from lib.invokeautomater.custom_types import Graph, Batch, PostData
from lib.invokeautomater.prompt import (OptionsList, PromptMixer)
from lib.invokeautomater.util import create_lora_node, create_organic_edges, create_organic_data, create_core_metadata, \
    create_organic_nodes
from lib.options.bondage import bondage
from lib.options.bottom import bottom
from lib.options.brutal import brutal
from lib.options.chastity import chastity
from lib.options.collar import collar
from lib.options.color import color
from lib.options.eye_color import eye_color
from lib.options.fuckbuddy import fuckbuddy
from lib.options.genitals import genitals
from lib.options.location import location
from lib.options.location_lighting import location_lighting
from lib.options.person import person
from lib.options.race import race
from lib.options.sex_actions import gangbang, gloryhole, masturbation
from lib.options.situation import situation
from lib.options.stockings import stockings
from lib.options.top import woman_top
from lib.tools.standard import *
from loras import lora_list


def get_prompt():
    selected_location = str(location)
    if selected_location in location_lighting:
        lighting = OptionsList(*location_lighting[selected_location])
    else:
        lighting = 'professional lighting'
    armor_style = OptionsList('fallout power armor')

    fucked_by = f"being fucked by {fuckbuddy}"
    brutal_sex = f'{brutal} sex, cum, semen, ejaculate, {genitals}'
    brutal_gangbang = f'{brutal_sex}, {gangbang}'
    brutal_gloryhole = f'{brutal_gangbang}, {gloryhole}'
    sex_block_2 = f'{brutal_sex}, {bondage}'
    vanilla_sex = f'{masturbation} loving sex romantic'
    stripping = f'stripping pole exotic dancing'
    cum = f'{OptionsList('loads', 'buckets', 'tubs', 'a downpour', 'oceans', 'a lake')} of cum'

    sex_happening = OptionsList(brutal_sex, fucked_by, sex_block_2, brutal_gangbang,
                                brutal_gloryhole, vanilla_sex, stripping)

    situation_block = f'{sex_happening}, {situation}, {selected_location}, {lighting}'
    # TODO: Refactor comments
    # Jordyn Characters
    generic_prompt = f'eager, slutty, {race} {person} {brutal} sex  cunt , {collar}, makeup, {eye_color} eyes,  {location}, {lighting}, tiny micro skimpy {color} {woman_top} and {color} {bottom}, {stockings}, {color} hair, {chastity}'
    vanessa = f'nuclear apocalypse slutty, human, asian, chinese, 19 year old woman, , super long brown hair, cleavage, '
    vault_dweller_vanessa = f'{vanessa} vault-tec, fallout, vault dweller, vault suit, armor'
    bound_vanessa = f'{vanessa}, naked, iron slave collar, {bondage}'
    shredded_vanessa = f'{vanessa}, shredded bloodied beaten bitten clothes torn to pieces'
    anti_words = [
        'score_6', 'score_5', 'score_4', 'pony', 'gaping', 'censored', 'furry',
        'white and black style', 'comic', 'panels', '3d, eyes_closed, closed',
        'childish', 'simple', 'cheap', 'easy', 'bad_anatomy', '3_arms', '3arms',
        '3_legs', '3legs', 'children', 'child', 'girl', 'boy', 'weird_legs', 'bad',
        'old', 'elderly', 'wrinkles'
    ]

    negative_prompt = ', '.join(anti_words)

    jordyn_characters = [generic_prompt, vanessa, bound_vanessa, vault_dweller_vanessa, shredded_vanessa]

    positive_prompt_mixer = PromptMixer(
        characters=jordyn_characters,
        situations=[brutal_sex, sex_block_2, sex_happening,
                    situation_block, situation, bondage, cum],

    ).prompts

    for generated_prompt in positive_prompt_mixer:
        yield str(generated_prompt), negative_prompt


if __name__ == "__main__":
    num_images = 300
    remix_every = 15
    prepend = True  # Insert at the top of the queue
    num_styles = num_images // remix_every
    bad_request = False

    images_submitted = 0
    while images_submitted < num_images:
        lora_nodes = []  # Create a new list of LoRa nodes for each batch
        num_loras = random.randint(1, 4)
        # new_node = create_lora_node('add-detail-xl', random.uniform(0, 2))
        # lora_nodes.append(new_node)
        for _ in range(num_loras):
            lora_name, hashvalue, key = random.choice(lora_list)
            new_node = create_lora_node(lora_name, hashvalue, key, random.uniform(-0.2, 1.2))
            lora_nodes.append(new_node)

        start = time.time()
        for i, (positive_prompt, negative_prompt) in enumerate(get_prompt()):
            if len(positive_prompt) < 10 or bad_request:
                break
            elif i % remix_every == 0 and i > 1:
                break
            seed = random.randint(1, 9999999999)
            core_metadata = create_core_metadata(negative_prompt=negative_prompt)
            organic_data = create_organic_data(seed, positive_prompt)
            organic_nodes = create_organic_nodes(core_metadata=core_metadata, negative_prompt=negative_prompt,
                                                 positive_prompt=positive_prompt, seed=seed)
            organic_nodes += lora_nodes  # Append the new LoRa node directly to organic_nodes
            organic_edges = create_organic_edges([x.id for x in lora_nodes])  # Pass only the current image's LoRa nodes

            graph = Graph('sdxl_text_to_image_graph', organic_nodes, organic_edges)
            batch = Batch(organic_data, graph, runs=1)
            synthetic_post_data = PostData(batch, prepend=prepend)

            # print('.\n.\n.\n')
            # dprint(positive_prompt, pprinted=True)
            quickwrite(positive_prompt + '\n\n', filename='prompts.txt', append=True)
            # print('.\n.\n.\n')

            # Short Circuit because the API changed
            images_submitted += 1
            continue
            # Unreachable Code
            # Send synthetic_post_data to the server or process it further
            url = 'http://192.168.1.121:9090/api/v1/queue/default/enqueue_batch'
            response = requests.post(url, json=synthetic_post_data.json)
            # print(response.status_code, num_loras)
            if response.status_code == 422:
                bad_request = True
            # For debugging, failures happen often enough we don't care
            # if response.status_code > 299:
            #     dprint(response.json(), is_json=True)
            #     response.raise_for_status()
            else:
                images_submitted += 1
            # pprint(response.json())
            # time.sleep(1)
        generation_time = time.time() - start
        print(f'Prompts Generated and Submitted in {round(generation_time, 4)}s')
        print('=' * 24)
        bad_request = False
