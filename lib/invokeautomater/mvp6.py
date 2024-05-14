import random
import time

import requests
from lib.types import Graph, Batch, PostData
from lib.util import create_lora_node, create_organic_edges, create_organic_data, create_core_metadata, \
    create_organic_nodes

from lib.invokeautomater.prompt import (OptionsList, Prompt)
from lib.options.adventurer_activities import adventurer_activities
from lib.options.bartender_activities import bartender_activities
from lib.options.basic_man_bottoms import basic_man_bottom
from lib.options.basic_man_top import basic_man_top
from lib.options.body_hair import body_hair
from lib.options.bondage import bondage
from lib.options.bottom import bottom
from lib.options.brutal import brutal
from lib.options.catholic_clothes import catholic_clothes
from lib.options.chastity import chastity
from lib.options.collar import collar
from lib.options.college_student_activities import college_student_activities
from lib.options.color import color
from lib.options.exercise_bottom import exercise_bottom
from lib.options.exercise_top import exercise_top
from lib.options.eye_color import eye_color
from lib.options.facial_hair import facial_hair
from lib.options.fuckbuddy import fuckbuddy
from lib.options.genitals import genitals
from lib.options.gilet import gilet
from lib.options.glasses import glasses
from lib.options.gym_activities import gym_activities
from lib.options.hair_color import hair_color
from lib.options.hairstyle import hairstyle
from lib.options.location import location
from lib.options.location_lighting import location_lighting
from lib.options.mage_activities import mage_activities
from lib.options.nationality import nationality
from lib.options.office_activities import office_worker_activities
from lib.options.person import person
from lib.options.piercings import piercings
from lib.options.priest_actions import priest_actions
from lib.options.professor_activities import professor_activities
from lib.options.race import race
from lib.options.sacreligous_fuck_zones import sacreligous_fuck_zones
from lib.options.sex_actions import gangbang, gloryhole
from lib.options.sex_activities_top import sex_activities_top
from lib.options.shy import shy
from lib.options.situation import situation
from lib.options.skirt import skirt
from lib.options.spreading_pussy import spreading_pussy
from lib.options.stockings import stockings
from lib.options.student_bottoms import student_bottoms
from lib.options.student_locations import student_locations
from lib.options.top import woman_top, top_open, woman_business_bottom, woman_business_top
from lib.options.yaoi_bara import yaoi_bara
from loras import lora_list


def get_prompt():
    selected_location = str(location)
    if selected_location:
        lighting = OptionsList(*location_lighting[selected_location])
    else:
        lighting = 'professional lighting'

    fucked_by = f"being fucked by {fuckbuddy}"
    sex_block_1 = f'{brutal} sex, cum, semen, ejaculate, penis, {gangbang}, {gloryhole}'
    sex_block_2 = f'{sex_block_1}, {bondage}'

    sex_happening = OptionsList(sex_block_1, fucked_by, sex_block_2)

    situation_block = f'{sex_happening}, {situation}, {selected_location}, {lighting}'

    # Jordyn Prompts
    generic_prompt = f'eager, slutty, {race} {person} {brutal} sex  cunt , {collar}, makeup, {eye_color} eyes,  {location}, {lighting}, tiny micro skimpy {color} {woman_top} and {color} {bottom}, {stockings}, {color} hair, {chastity}'
    rapehelper = f'posing, brainless, vapid, happy, woman, white latex crop top, short pink hair, blue latex stockings, no panties, cunt, pussy, vagina, '
    rapehelping = OptionsList(f'holding down another woman', 'pinning a woman to the ground', 'tackling a woman')
    stacy = f' posing, sexy skimpy tiny micro business suit, {skirt}, heels, stockings, blonde, pink highlights, happy, '
    bikini_bitch = f'posing, sexy skimpy tiny micro bikini dress heels stockings {hair_color} hair {color} highlights, '
    student = f'college student {person}, posing, sexy skimpy {color} {student_bottoms} heels {stockings} {hair_color} hair {color} highlights, {student_locations}'
    gymgoer = f'{race} woman, with {hair_color} hair and {eye_color} eyes, at gym wearing {color} {exercise_top} and {color}  {exercise_bottom}'
    ethan = f'tall man, with long black hair and light brown eyes, wearing {color} {basic_man_top}  and {color} {basic_man_bottom}'
    mimi = f'asian athletic fit toned woman with {hair_color} hair wearing {exercise_top} and {exercise_bottom}'
    jack = f'european skinny tall man with shaggy brown hair wearing {basic_man_top} and {basic_man_bottom}'
    aerys = f'european japanese fit woman with white hair with pink highlights wearing a black and pink minidress with thigh high boots and stockings, mage, staff, magic, fantasy'
    cheerleader = f'{nationality} college student with {hair_color} hair in {hairstyle}, wearing a {color} and {color} cheerleading uniform with matching pom-poms, energetic, cheering for her team, college life, sports, cheerleading'
    mimi_bound = f'nude japanese fit toned woman with black hair handcuffed crying bleeding breast'
    zoe = f' french woman with blonde hair double D cup tits large breasts very large boobs in uniform black pants, black heels, a white button-up with {gilet}, {top_open}'
    elizabeth = f'Adult european woman black hair with green highlights. White blouse green maxi skirt stockings heels.'
    young_elizabeth = f'young woman with black hair wearing {woman_top} and {bottom}'
    barbara = f'adult {race} woman with short black hair wearing {woman_business_bottom} and {woman_business_top}'

    mimi_activitites = OptionsList('answering the door', f'being fucked by {jack}', f'having sex with {jack}',
                                   f'being punched by {rapehelper}', 'opening the door',
                                   'standing near the door light streaming in sunlight', 'crying', 'walking and crying',
                                   f'being dragged by {jack}', f'being pinned to the ground by {rapehelper}',
                                   'being slammed to the ground',
                                   'being slammed against the wall')

    # Thyrsos Prompts
    big_beefy_men_with_pussies = f'beefy sexy man muscular, pussy, trans, {hair_color} hair, {woman_top}, huge pecs, {body_hair}, big ass, handsome, masculine, tall, broad, {spreading_pussy}, {shy}, gay, {yaoi_bara}, {facial_hair}'
    wanton_priest = f'priest, man, religion, religious, church, sexy, black clothing, crucifix, rosary, {glasses}, {chastity}, {catholic_clothes}, {sacreligous_fuck_zones}, {priest_actions}, no underwear, {gloryhole}, {gangbang}'
    office_babygirl = f'{glasses}, {chastity}, big ass, slim, lithe muscle, normal pecs, {piercings} , {hair_color}, 7:3 hair part, tight pants, white button down shirt, pens in shirt pockets, ripped pants, {bondage}, tie, {gangbang}, gay, {yaoi_bara}, trans, {genitals}'

    anti_words = [
        'score_6', 'score_5', 'score_4', 'pony', 'gaping', 'censored', 'furry',
        'white and black style', 'comic', 'panels', '3d, eyes_closed, closed',
        'childish', 'simple', 'cheap', 'easy', 'bad_anatomy'
    ]

    negative_prompt = ', '.join(anti_words)

    prompt_0 = Prompt(characters=[
        big_beefy_men_with_pussies,
        stacy,
        rapehelper,
        wanton_priest,
        bikini_bitch,
        generic_prompt,
        office_babygirl,
        cheerleader
    ], actions_or_situations=[
        priest_actions,
        situation_block,
    ])

    prompt_1 = Prompt(characters=[ethan,
                                  student,
                                  bikini_bitch,
                                  generic_prompt,
                                  rapehelper,
                                  gymgoer
                                  ],
                      actions_or_situations=[rapehelping,
                                             situation_block,
                                             college_student_activities,
                                             gym_activities,
                                             sex_activities_top,
                                             professor_activities])

    prompt_2 = Prompt(characters=[ethan,
                                  student,
                                  bikini_bitch,
                                  generic_prompt,
                                  rapehelper,
                                  gymgoer,
                                  big_beefy_men_with_pussies,
                                  wanton_priest
                                  ],
                      actions_or_situations=[rapehelping,
                                             situation_block,
                                             college_student_activities,
                                             gym_activities,
                                             sex_activities_top,
                                             professor_activities,
                                             priest_actions
                                             ])

    ethan_prompt = Prompt(characters=[ethan], actions_or_situations=[professor_activities],
                          add_empty_characters=False)

    elizabeth_ethan_prompt = Prompt(characters=[elizabeth, ethan],
                                    actions_or_situations=[professor_activities, sex_happening, sex_activities_top,
                                                           sex_happening])
    young_elizabeth_prompt = Prompt(characters=[young_elizabeth, ethan],
                                    actions_or_situations=[college_student_activities])

    gym_slut_prompt = Prompt(characters=[mimi, gymgoer], actions_or_situations=[mimi_activitites],
                             add_empty_characters=False)

    cheerleader_prompt = Prompt(characters=[cheerleader], actions_or_situations=[college_student_activities,
                                                                                 'cheerleading',
                                                                                 'at the gym',
                                                                                 sex_happening])

    aerys_rapehelper_prompt = Prompt(characters=[aerys, rapehelper],
                                     actions_or_situations=[mage_activities, situation_block, adventurer_activities])
    aerys_prompt = Prompt(characters=[aerys],
                          actions_or_situations=[mage_activities, situation_block, adventurer_activities])

    rapehelper_prompt = Prompt(characters=[rapehelper, ethan], actions_or_situations=[situation_block, rapehelping])

    mimi_prompt = Prompt(characters=[mimi, mimi_bound],
                         actions_or_situations=[mimi_activitites, sex_happening, bondage])

    zoe_prompt = Prompt(characters=[zoe], actions_or_situations=[bartender_activities, sex_happening, bondage])

    barbara_prompt = Prompt(characters=[barbara],
                            actions_or_situations=[situation_block, sex_block_1, sex_happening, 'masturbating',
                                                   office_worker_activities, bondage, sex_block_2])
    slut_prompt = random.choice(
        [cheerleader_prompt, aerys_prompt,
         rapehelper_prompt, gym_slut_prompt,
         mimi_prompt, zoe_prompt, young_elizabeth_prompt,
         barbara_prompt])

    positive_prompts = [prompt_0, prompt_1, prompt_2, gym_slut_prompt, aerys_prompt, aerys_rapehelper_prompt,
                        rapehelper_prompt,
                        cheerleader, slut_prompt, mimi_prompt, zoe_prompt,
                        elizabeth_ethan_prompt, young_elizabeth_prompt,
                        barbara_prompt]

    positive_prompt = random.choice(positive_prompts)

    return str(positive_prompt), negative_prompt


if __name__ == "__main__":
    num_images = 500
    bad_request = False
    for batch in range(num_images // 10):
        lora_nodes = []  # Create a new list of LoRa nodes for each batch
        num_loras = random.randint(1, 4)
        new_node = create_lora_node('add-detail-xl', random.uniform(0, 2))
        lora_nodes.append(new_node)
        for _ in range(num_loras):
            lora_name = random.choice(lora_list)
            new_node = create_lora_node(lora_name, random.uniform(-0.2, 1.2))
            lora_nodes.append(new_node)
        for i in range(10):
            positive_prompt, negative_prompt = get_prompt()
            if len(positive_prompt) < 10 or bad_request:
                continue
            seed = random.randint(1, 9999999999)
            core_metadata = create_core_metadata(negative_prompt=negative_prompt)
            organic_data = create_organic_data(seed, positive_prompt)
            organic_nodes = create_organic_nodes(core_metadata=core_metadata, negative_prompt=negative_prompt,
                                                 positive_prompt=positive_prompt, seed=seed)
            organic_nodes += lora_nodes  # Append the new LoRa node directly to organic_nodes
            organic_edges = create_organic_edges([x.id for x in lora_nodes])  # Pass only the current image's LoRa nodes

            graph = Graph('sdxl_text_to_image_graph', organic_nodes, organic_edges)
            batch = Batch(organic_data, graph, runs=1)
            synthetic_post_data = PostData(batch, prepend=True)
            # Send synthetic_post_data to the server or process it further

            url = 'http://192.168.1.121:9090/api/v1/queue/default/enqueue_batch'
            response = requests.post(url, json=synthetic_post_data.json)
            print(response.status_code, num_loras)
            if response.status_code == 422:
                bad_request = True
            # pprint(response.json())
            time.sleep(1)
        bad_request = False
