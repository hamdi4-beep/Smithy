import random
import time

import requests

from lib.invokeautomater.custom_types import Graph, Batch, PostData
from lib.invokeautomater.prompt import (OptionsList, PromptMixer)
from lib.invokeautomater.util import create_lora_node, create_organic_edges, create_organic_data, create_core_metadata, \
    create_organic_nodes
from lib.options.basic_man_bottoms import basic_man_bottom
from lib.options.basic_man_top import basic_man_top
from lib.options.body_hair import body_hair
from lib.options.bondage import bondage
from lib.options.bottom import bottom
from lib.options.brutal import brutal
from lib.options.catholic_clothes import catholic_clothes
from lib.options.chastity import chastity
from lib.options.collar import collar
from lib.options.color import color
from lib.options.exercise_bottom import exercise_bottom
from lib.options.exercise_top import exercise_top
from lib.options.eye_color import eye_color
from lib.options.facial_hair import facial_hair
from lib.options.fuckbuddy import fuckbuddy
from lib.options.genitals import genitals
from lib.options.gilet import gilet
from lib.options.glasses import glasses
from lib.options.hair_color import hair_color
from lib.options.location import location
from lib.options.location_lighting import location_lighting
from lib.options.nationality import nationality
from lib.options.person import person
from lib.options.piercings import piercings
from lib.options.priest_actions import priest_actions
from lib.options.race import race
from lib.options.sacreligous_fuck_zones import sacreligous_fuck_zones
from lib.options.sex_actions import gangbang, gloryhole, masturbation
from lib.options.shy import shy
from lib.options.situation import situation
from lib.options.skirt import skirt
from lib.options.species import species
from lib.options.spreading_pussy import spreading_pussy
from lib.options.stockings import stockings
from lib.options.student_bottoms import student_bottoms
from lib.options.student_locations import student_locations
from lib.options.top import woman_top, top_open, woman_business_bottom, woman_business_top
from lib.options.weapon import weapon
from lib.options.yaoi_bara import yaoi_bara
from loras import lora_list


def get_prompt():
    selected_location = str(location)
    if selected_location in location_lighting:
        lighting = OptionsList(*location_lighting[selected_location])
    else:
        lighting = 'professional lighting'
    armor_style = OptionsList('halo', 'odst', 'mass effect', 'scifi', 'sleek')

    fucked_by = f"being fucked by {fuckbuddy}"
    brutal_sex = f'{brutal} sex, cum, semen, ejaculate, {genitals}'
    brutal_gangbang = f'{brutal_sex}, {gangbang}'
    brutal_gloryhole = f'{brutal_gangbang}, {gloryhole}'
    sex_block_2 = f'{brutal_sex}, {bondage}'
    vanilla_sex = f'{masturbation} loving sex romantic'
    stripping = f'stripping pole exotic dancing'

    sex_happening = OptionsList(brutal_sex, fucked_by, sex_block_2, brutal_gangbang,
                                brutal_gloryhole, vanilla_sex, stripping)

    situation_block = f'{sex_happening}, {situation}, {selected_location}, {lighting}'
    # TODO: Refactor comments
    # Jordyn Characters
    generic_prompt = f'eager, slutty,{species} {race} {person} {brutal} sex  cunt , {collar}, makeup, {eye_color} eyes,  {location}, {lighting}, tiny micro skimpy {color} {woman_top} and {color} {bottom}, {stockings}, {color} hair, {chastity}'
    rapehelper = f'posing, brainless, vapid, happy, woman, white latex crop top, short pink hair, blue latex stockings, no panties, cunt, pussy, vagina, crotch tattoo'
    rapehelping = OptionsList(f'holding down another woman', 'pinning a woman to the ground', 'tackling a woman')
    stacy = f' posing, sexy skimpy tiny micro business suit, {skirt}, heels, stockings, blonde, pink highlights, happy, '
    bikini_bitch = f'posing, sexy skimpy tiny micro bikini dress heels stockings {hair_color} hair {color} highlights, '
    student = f'college student {person}, posing, sexy skimpy {color} {student_bottoms} heels {stockings} {hair_color} hair {color} highlights, {student_locations}'
    gymgoer = f'{race} woman, with {hair_color} hair and {eye_color} eyes, at gym wearing {color} {exercise_top} and {color}  {exercise_bottom}'
    ethan = f'tall man, with long black hair and light brown eyes, wearing {color} {basic_man_top}  and {color} {basic_man_bottom}'
    mimi = f'asian athletic fit toned woman with {hair_color} hair wearing {exercise_top} and {exercise_bottom}'
    jack = f'european skinny tall man with shaggy brown hair wearing {basic_man_top} and {basic_man_bottom}'
    aerys = f'european japanese fit woman with white hair with pink highlights wearing a black and pink minidress with thigh high boots and stockings, mage, staff, magic, fantasy'
    cheerleader = f'{nationality} wearing a {color} and {color} cheerleading uniform energetic sports'
    mimi_bound = f'nude naked japanese fit toned woman with black hair handcuffed crying bleeding heavily wounded breast'
    zoe = f' french woman with blonde hair double D cup tits large breasts very large boobs in uniform black pants, black heels, a white button-up with {gilet}, {top_open}'
    elizabeth = f'Adult european woman black hair with green highlights. White blouse green maxi skirt stockings heels.'
    young_elizabeth = f'young woman with black hair wearing {woman_top} and {bottom}'
    barbara = f'adult japanese woman with short black hair wearing {woman_business_bottom} and {woman_business_top}'
    john_wick = f'mid length straight black hair,romanian {person}, mustache and goatee, black suit, black tie, white shirt, using {weapon}'
    master_chief = f'very tall, muscular {person}, {armor_style} armor, {color} power armor, spartan, using {weapon} and {weapon} '
    sexy_master_chief = f'{master_chief} {fucked_by}, {genitals}, lingerie'
    sexy_devil = f'{person}, horns, pointed tail, arrow tail, bat wings, {color} skin, flames, sexy, lingerie'
    sexy_angel = f'halo, feathery wings, white clothes, wielding {weapon}, {person}, lingerie, holy light, angelic, sexy'
    battle_angel = f'{sexy_angel} in {armor_style} armor'
    angel_cow = f'{sexy_angel} cow print'
    devil_cow = f'{sexy_devil} cow print'
    milf_pilot = f'milf huge tits breasts boobs long straight blonde hair slutty, cleavage. pilot uniform doctor business suit'
    biker_bitch = f'{person} with undercut red highlights brown black hair red shirt black leather jacket tan skin huge boobs bolt-ons, lots of tattoos'
    mousy_brunette = f'21 year old woman with wavy brown hair petite t-shirt and jeans large bruises'
    curly_redhead = f'25 year old woman with curly red hair and a curvy figure, wearing a sundress'
    straight_blonde = f'30 year old woman with straight blonde hair and an athletic build, dressed in business attire'
    wavy_brunette = f'18 year old woman with wavy dark brown hair and a slim figure, sporting a casual hoodie and leggings'
    curly_black_haired = f'28 year old woman with tight curly black hair and a plus-size frame, wearing a colorful maxi dress'
    straight_auburn = f'35 year old woman with straight auburn hair and a tall, slender build, in a chic cocktail dress'
    wavy_grey = f'40 year old woman with wavy grey hair and a medium build, dressed in a stylish blazer and trousers'
    curly_blonde = f'22 year old woman with curly blonde hair and a petite body type, in a cute tank top and shorts'
    straight_brown_haired = f'27 year old woman with straight light brown hair and an hourglass figure, wearing a formal gown'
    wavy_brunette_teen = f'19 year old woman with wavy chestnut hair and a slender physique, dressed in a trendy crop top and skirt'
    curly_redhead_young_adult = f'23 year old woman with curly ginger hair and an athletic build, wearing a sporty tank top and yoga pants'
    straight_blonde_mid_thirties = f'34 year old woman with straight platinum blonde hair and a statuesque figure, in an elegant evening dress'
    wavy_dark_haired_forties = f'45 year old woman with wavy black hair and a full-bodied shape, dressed in a professional suit'
    curly_auburn_senior = f'50 year old woman with curly auburn hair and a mature, dignified build, wearing a classic cardigan and slacks'
    straight_grey_haired_grandmother = f'60 year old woman with straight silver hair and a grandmotherly figure, in a cozy sweater and jeans'
    wavy_blonde_youngster = f'20 year old woman with wavy golden hair and a youthful, slender frame, in a fun summer dress'
    curly_brown_haired_adult = f'29 year old woman with tight curly brown hair and a curvaceous figure, wearing a form-fitting jumpsuit'
    straight_black_haired_thirties = f'32 year old woman with straight jet-black hair and a toned build, in a sleek leather jacket and pants'
    wavy_grey_haired_mid_forties = f'46 year old woman with wavy grey-streaked hair and a well-rounded physique, in a comfortable tunic and leggings'
    curly_blonde_fifties = f'55 year old woman with soft curly blonde hair and a gracefully aging body, in an elegant blouse and skirt'
    straight_red_haired_sixties = f'65 year old woman with straight reddish hair and a senior figure, in a warm knit sweater and corduroy pants'
    wavy_auburn_twenties = f'24 year old woman with wavy auburn hair and a lively, fit physique, in a chic mini dress and heels'
    curly_grey_haired_thirties = f'37 year old woman with curly grey-flecked hair and a confident build, in a stylish business casual outfit'
    straight_brown_haired_forties = f'42 year old woman with straight light brown hair and a balanced, healthy figure, in a casual blouse and capris'
    wavy_black_haired_fifties = f'58 year old woman with wavy raven hair and a distinguished presence, in a sophisticated suit and blouse'
    curly_blonde_sixties = f'62 year old woman with curly golden locks and a timeless elegance, in a tasteful dress and cardigan'
    straight_grey_haired_seventies = f'70 year old woman with straight salt-and-pepper hair and a senior charm, in a comfortable knit top and trousers'
    wavy_brunette_teenager = f'18 year old woman with wavy dark hair and a slim build, wearing a denim jacket and leggings'
    curly_redhead_in_twenties = f'26 year old woman with fiery curly red hair and a fit physique, in a casual t-shirt and shorts'
    straight_blonde_thirties = f'33 year old woman with sleek straight blonde hair and a medium build, in a tailored blazer and slacks'
    wavy_brunette_forties = f'47 year old woman with wavy chestnut hair and a curvy figure, in an elegant wrap dress'
    wavy_red_haired_young_adult = f'22 year old woman with wavy ginger hair and an athletic body, in a sporty crop top and leggings'
    curly_blonde_mid_thirties = f'35 year old woman with curly blonde hair and an hourglass figure, in a form-fitting cocktail dress'
    basketball_bimbo = '22 year old blonde woman with wavy straight hair wearing tiny basketball shorts and a crop top'
    blue_heroine = 'blue hair large ass big tits bodysuit ornate sword woman anime fantasy heroine'
    wavy_auburn_fifties = f'51 year old woman with wavy auburn hair and a graceful presence, in a flowing blouse and skirt set'
    naomi = f'28 year old chinese woman long straight black hair professional attire black eyes subtle makeup refined wealthy healthy'
    rina = f'19 year old chinese woman long straight black hair casual attire t-shirt and shorts artist creative tattoos'
    jack_harrison = f'27 year old white fit man with short dirty blonde hair, wearing a white button up shirt under a blazer with dark jeans and a belt, wearing a watch.  Sitting relaxed on a couch in a pent house living room. Great view of a city through the floor to ceiling windows behind him. Phone in hand and notepads and pens spread over the couch around him. sinister cruel'
    mimi_activitites = OptionsList('answering the door', f'being fucked by {jack}', f'having sex with {jack}',
                                   f'being punched by {rapehelper}', 'opening the door',
                                   'standing near the door light streaming in sunlight', 'crying', 'walking and crying',
                                   f'being dragged by {jack}', f'being pinned to the ground by {rapehelper}',
                                   'being slammed to the ground',
                                   'being slammed against the wall')
    # TODO:Refactor comment
    # Thyrsos Prompts
    big_beefy_men_with_pussies = f'beefy sexy man muscular, pussy, trans, {hair_color} hair, {woman_top}, huge pecs, {body_hair}, big ass, handsome, masculine, tall, broad, {spreading_pussy}, {shy}, gay, {yaoi_bara}, {facial_hair}'
    wanton_priest = f'priest, man, religion, religious, church, sexy, black clothing, crucifix, rosary, {glasses}, {chastity}, {catholic_clothes}, {sacreligous_fuck_zones}, {priest_actions}, no underwear, {gloryhole}, {gangbang}'
    office_babygirl = f'{glasses}, {chastity}, man, big ass, slim, lithe muscle, normal pecs, {piercings} , {hair_color}, 7:3 hair part, tight pants, white button down shirt, pens in shirt pockets, ripped pants, {bondage}, tie, {gangbang}, gay, {yaoi_bara}, trans, {genitals}'
    olivine = f'light green hair, green eyes, peach skintone, side parted hair, big pecs, man, nipple piercings with jewels, body chain, green stone jewelry,{priest_actions}, {chastity}, {sacreligous_fuck_zones}, {bondage}, {gangbang}, {genitals}, gay, handsome, muscular, holy book'
    edmond = f'long sky blue hair, ponytail, bangs, light skin, skin tight clothing, large sapphire on right hand, sword, rapier, blue eyes, big ass, thick thighs, {genitals}'
    vash = f'yellow blonde spiky hair, man, lots of scars, blue eyes, round yellow sunglasses, red coat, black pants, prosthetic green left arm, skinny, {genitals}, mole by left eye, desert eagle, giant pistol, left ear piercing, undercut'
    knives = f'pale skin, {genitals}, man, giant oversized puffy white puffer coat, muscular, ripped, jacked, white body suit with light blue markings, platinum blonde spiky hair, blue eyes, mole by right eye, lots and lots of vines made of knives'
    toji = f' straight black hair, bangs, man, muscular, ripped, black eyes, small scar at corner of right lip, {genitals}, black shirt with white puffy pants, white sweater with black pants, using {weapon}'
    ashton = f' dark red styled hair, tanned, man, lots of tattoos, muscular, ripped, amber eyes, masculine, large pecs, large ass, rude, confident, lots of piercings, {genitals}'
    yuuji = f' jacked, muscular, pink undercut, brown eyes, happy, smile, athletic, hot, {genitals}'
    ogata = f'japanese man, average height, muscular, handsome, square jaw, black slicked back hair, undercut, single strand of hair in face, cheek scars, goatee, black eyes, eyeliner, squared off brows, dentist, {genitals}, scrubs, dental office, face mask'
    yuusaku = f'japanese man, tall, lithe muscle, slim, handsome, angular jaw'
    spock = f'pointed ears, pale skin, pink lips, tall, thin, lithe muscle, muscular, jacked, pointed eyebrows, super straight bowl cut, slightly fluffy bowl cut, angular features, blue shirt, black pants, black boots, black cloak, {genitals}'

    anti_words = [
        'score_6', 'score_5', 'score_4', 'pony', 'gaping', 'censored', 'furry',
        'white and black style', 'comic', 'panels', '3d, eyes_closed, closed',
        'childish', 'simple', 'cheap', 'easy', 'bad_anatomy', '3_arms', '3arms',
        '3_legs', '3legs', 'children', 'child', 'girl', 'boy', 'weird_legs', 'bad',
        'old', 'elderly', 'wrinkles'
    ]

    negative_prompt = ', '.join(anti_words)

    jordyn_characters = [stacy, rapehelper, bikini_bitch, cheerleader, student, gymgoer, ethan, mimi, aerys,
                         mimi, mimi_bound, zoe, elizabeth, young_elizabeth, barbara, generic_prompt, john_wick,
                         sexy_master_chief, sexy_angel, sexy_devil, battle_angel, angel_cow, devil_cow, milf_pilot,
                         biker_bitch, mousy_brunette, curly_redhead, straight_blonde, wavy_brunette, curly_black_haired,
                         straight_auburn,
                         wavy_grey,
                         curly_blonde,
                         straight_brown_haired,
                         wavy_brunette_teen,
                         curly_redhead_young_adult,
                         straight_blonde_mid_thirties,
                         wavy_dark_haired_forties,
                         curly_auburn_senior,
                         straight_grey_haired_grandmother,
                         wavy_blonde_youngster,
                         curly_brown_haired_adult,
                         straight_black_haired_thirties,
                         wavy_grey_haired_mid_forties,
                         curly_blonde_fifties,
                         straight_red_haired_sixties,
                         wavy_auburn_twenties,
                         curly_grey_haired_thirties,
                         straight_brown_haired_forties,
                         wavy_black_haired_fifties,
                         curly_blonde_sixties,
                         straight_grey_haired_seventies,
                         wavy_brunette_teenager,
                         curly_redhead_in_twenties,
                         straight_blonde_thirties,
                         wavy_brunette_forties,
                         wavy_red_haired_young_adult,
                         curly_blonde_mid_thirties,
                         wavy_auburn_fifties, basketball_bimbo,
                         blue_heroine, naomi, rina, jack_harrison]

    thyrsos_characters = [big_beefy_men_with_pussies, office_babygirl, wanton_priest, olivine, edmond, vash, knives,
                          toji, master_chief, ashton, yuuji, ogata, yuusaku, spock]

    thyrsos_excluded_situations = [rapehelping, mimi_activitites]

    positive_prompt_mixer = PromptMixer(
        characters=jordyn_characters + thyrsos_characters,
        situations=[rapehelping, brutal_sex, sex_block_2, sex_happening,
                    situation_block, situation, bondage, mimi_activitites],
        situations_exclusions={character: thyrsos_excluded_situations for character in thyrsos_characters}
    ).prompts

    for generated_prompt in positive_prompt_mixer:
        yield str(generated_prompt), negative_prompt


if __name__ == "__main__":
    num_images = 5000
    remix_every = 15
    num_styles = num_images // remix_every
    bad_request = False

    images_submitted = 0
    while images_submitted < num_images:
        lora_nodes = []  # Create a new list of LoRa nodes for each batch
        num_loras = random.randint(1, 4)
        new_node = create_lora_node('add-detail-xl', random.uniform(0, 2))
        lora_nodes.append(new_node)
        for _ in range(num_loras):
            lora_name = random.choice(lora_list)
            new_node = create_lora_node(lora_name, random.uniform(-0.2, 1.2))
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
            synthetic_post_data = PostData(batch, prepend=True)
            # Send synthetic_post_data to the server or process it further

            url = 'http://192.168.1.121:9090/api/v1/queue/default/enqueue_batch'
            response = requests.post(url, json=synthetic_post_data.json)
            # print(response.status_code, num_loras)
            if response.status_code == 422:
                bad_request = True
            else:
                images_submitted += 1
            # pprint(response.json())
            # time.sleep(1)
        generation_time = time.time() - start
        print(f'Prompts Generated and Submitted in {round(generation_time, 4)}s')
        print('=' * 24)
        bad_request = False
