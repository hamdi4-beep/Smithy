import random

from lib.options.location_lighting import location_lighting
from .constants import model_name, long_side, short_side
from .custom_types import Edge, Node, FieldItem
from .prompt import OptionsList


def nodes_to_dict(nodes):
    return {node.id: node for node in nodes}


def edges_to_dict_by_source(edges):
    return {edge.source: edge for edge in edges}


def edges_to_dict_by_destination(edges):
    return {edge.destination: edge for edge in edges}


def edges_to_dict_by_source_field(edges):
    return {edge.source_field: edge for edge in edges}


def edges_to_dict_by_destination_field(edges):
    return {edge.destination_field: edge for edge in edges}


def create_lora_node(lora_name, hashvalue, key, weight, base_model='sdxl'):
    node_id = f'lora_loader_{lora_name}'
    lora_node = Node(
        node_id=node_id,
        node_type='sdxl_lora_loader',
        is_intermediate=True,
        hash=hashvalue,
        lora={'base': base_model, 'name': lora_name, 'type': 'lora', 'hash': hashvalue, 'key': key},
        weight=weight
    )

    return lora_node


def create_core_metadata(negative_prompt, base_model='sdxl',
                         model_name='ponyDiffusionV6XL_v6StartWithThisOne', vae_model_name='sdxl-1-0-vae-fix',
                         cfg_rescale_multiplier=0.5, cfg_scale=7.5, scheduler='dpmpp_2m',
                         steps=84):
    height = random.choice([long_side, short_side])
    if height == long_side:
        width = short_side
    else:
        width = long_side

    core_metadata = Node('core_metadata', 'core_metadata', cfg_rescale_multiplier=cfg_rescale_multiplier,
                         cfg_scale=cfg_scale, generation_mode='sdxl_txt2img',
                         height=height,
                         model={
                             'model': base_model,
                             'name': model_name,
                             'type': 'main',
                             'base': base_model,
                             'key': 'c6b9635d-a662-4418-b57d-38c4e461be6d',
                             'hash': 'blake3:e0bb278c0127a4ac4267498174e0226d6a0a77a636bdf82b770cf05d5b85d3ca'
                         },
                         negative_prompt=negative_prompt, negative_style_prompt=negative_prompt,
                         rand_device='cpu', scheduler=scheduler, steps=steps, width=width,
                         )
    return core_metadata


def create_organic_data(seed, positive_prompt):
    organic_data = [
        [
            FieldItem('seed', [seed], 'noise'),
            FieldItem('seed', [seed], 'core_metadata'),
            FieldItem('prompt', [positive_prompt], 'positive_conditioning'),
            FieldItem('positive_prompt', [positive_prompt], 'core_metadata'),
            FieldItem('style', [positive_prompt], 'positive_conditioning'),
            FieldItem('positive_style_prompt', [positive_prompt], 'core_metadata')
        ]
    ]
    return organic_data


def create_organic_nodes(core_metadata, seed, positive_prompt, negative_prompt, base_model='sdxl',
                         vae_model_name='sdxl-1-0-vae-fix', cfg_rescale_multiplier=0.5,
                         cfg_scale=7.5, scheduler='dpmpp_2m', steps=42):
    height = random.choice([long_side, short_side])
    if height == long_side:
        width = short_side
    else:
        width = long_side

    organic_nodes = [
        core_metadata,
        Node('latents_to_image', 'l2i', is_intermediate=True, fp32=True, use_cache=True),
        # Node('linear_ui_output', 'linear_ui_output', is_intermediate=False, use_cache=True),
        Node('negative_conditioning', 'sdxl_compel_prompt', is_intermediate=True, prompt=negative_prompt,
             style=negative_prompt),
        Node('noise', 'noise', is_intermediate=True, height=height, seed=seed, use_cpu=True, width=width),
        Node('positive_conditioning', 'sdxl_compel_prompt', is_intermediate=True, prompt=positive_prompt,
             style=positive_prompt),
        Node('sdxl_denoise_latents', 'denoise_latents', is_intermediate=True,
             cfg_rescale_multiplier=cfg_rescale_multiplier, cfg_scale=cfg_scale,
             denoising_end=1, denoising_start=0, scheduler=scheduler, steps=steps),
        Node('sdxl_model_loader', 'sdxl_model_loader', is_intermediate=True,
             model={
                 'base': base_model,
                 'name': model_name,
                 'type': 'main',
                 'key': 'c6b9635d-a662-4418-b57d-38c4e461be6d',
                 'hash': 'blake3:e0bb278c0127a4ac4267498174e0226d6a0a77a636bdf82b770cf05d5b85d3ca'
             })
    ]
    return organic_nodes


def create_organic_edges(lora_nodes=None):
    organic_edges = [
        Edge('conditioning', 'positive_conditioning', 'positive_conditioning', 'sdxl_denoise_latents'),
        Edge('conditioning', 'negative_conditioning', 'negative_conditioning', 'sdxl_denoise_latents'),
        Edge('noise', 'noise', 'noise', 'sdxl_denoise_latents'),
        Edge('latents', 'sdxl_denoise_latents', 'latents', 'latents_to_image'),
        Edge('metadata', 'core_metadata', 'metadata', 'latents_to_image'),
        Edge('vae', 'vae_loader', 'vae', 'latents_to_image'),
        # Edge('image', 'latents_to_image', 'image', 'linear_ui_output')
    ]

    # Circuit Breaker
    if not lora_nodes:
        return organic_edges

    # Chain the LoRA nodes together
    for i in range(len(lora_nodes) - 1):
        current_lora = lora_nodes[i]
        next_lora = lora_nodes[i + 1]
        organic_edges.append(Edge('unet', current_lora, 'unet', next_lora))
        organic_edges.append(Edge('clip', current_lora, 'clip', next_lora))
        organic_edges.append(Edge('clip2', current_lora, 'clip2', next_lora))

    # Connect the first LoRA node to the sdxl_model_loader and the last LoRA node to the sdxl_denoise_latents
    organic_edges.append(Edge('unet', 'sdxl_model_loader', 'unet', lora_nodes[0]))
    organic_edges.append(Edge('clip', 'sdxl_model_loader', 'clip', lora_nodes[0]))
    organic_edges.append(Edge('clip2', 'sdxl_model_loader', 'clip2', lora_nodes[0]))
    organic_edges.append(Edge('unet', lora_nodes[-1], 'unet', 'sdxl_denoise_latents'))
    organic_edges.append(Edge('clip', lora_nodes[-1], 'clip', 'positive_conditioning'))
    organic_edges.append(Edge('clip', lora_nodes[-1], 'clip', 'negative_conditioning'))
    organic_edges.append(Edge('clip2', lora_nodes[-1], 'clip2', 'positive_conditioning'))
    organic_edges.append(Edge('clip2', lora_nodes[-1], 'clip2', 'negative_conditioning'))

    return organic_edges


def get_lighting(selected_location):
    if selected_location:
        lighting = OptionsList(*location_lighting[selected_location])
    else:
        lighting = 'professional lighting'
    return lighting
