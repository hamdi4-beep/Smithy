import json
import random

import requests
from lib.types import FieldItem, Edge, Node, Graph, Batch, PostData

seed = random.randint(1, 9999999999)
positive_prompt = 'score_9, score_8_up, score_7_up, makeup, blue eyes, eager, slutty, gas station, tiny micro skimpy red dress, red hair'
negative_prompt = 'score_6, score_5, score_4, pony, gaping, muscular, censored, furry, white and black style, comic, panels'

organic_data = [
    [
        FieldItem('seed', [seed], 'noise'),
        FieldItem('seed', [seed], 'core_metadata'),
        FieldItem('prompt', [
            positive_prompt],
                  'positive_conditioning'),
        FieldItem('positive_prompt', [
            positive_prompt],
                  'core_metadata'),
        FieldItem('style', [
            positive_prompt],
                  'positive_conditioning'),
        FieldItem('positive_style_prompt', [
            positive_prompt],
                  'core_metadata')
    ]
]

organic_nodes = [
    Node('core_metadata', 'core_metadata', cfg_rescale_multiplier=0.5, cfg_scale=7.5, generation_mode='sdxl_txt2img',
         height=1368,
         model={'base_model': 'sdxl', 'model_name': 'ponyDiffusionV6XL_v6StartWithThisOne', 'model_type': 'main'},
         negative_prompt=negative_prompt,
         negative_style_prompt=negative_prompt,
         rand_device='cpu', scheduler='dpmpp_2m', steps=42, width=768,
         vae={'base_model': 'sdxl', 'model_name': 'sdxl-1-0-vae-fix'}),
    Node('latents_to_image', 'l2i', is_intermediate=True, fp32=True, use_cache=False),
    Node('linear_ui_output', 'linear_ui_output', is_intermediate=False, use_cache=False),
    Node('lora_loader_add-detail-xl', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': 'sdxl', 'model_name': 'add-detail-xl'}, weight=1.13),
    Node('lora_loader_SueYuu_Style_Pony_XL', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': 'sdxl', 'model_name': 'SueYuu_Style_Pony_XL'}, weight=0.75),
    Node('lora_loader_Diathorn_PDXL', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': 'sdxl', 'model_name': 'Diathorn_PDXL'}, weight=0.75),
    Node('lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': 'sdxl', 'model_name': 'Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL'}, weight=0.75),
    Node('lora_loader_cutesexyrobutts_style_xl_goofy', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': 'sdxl', 'model_name': 'cutesexyrobutts_style_xl_goofy'}, weight=0.75),
    Node('negative_conditioning', 'sdxl_compel_prompt', is_intermediate=True,
         prompt=negative_prompt,
         style=negative_prompt),
    Node('noise', 'noise', is_intermediate=True, height=1368, seed=3420790896, use_cpu=True, width=768),
    Node('positive_conditioning', 'sdxl_compel_prompt', is_intermediate=True,
         prompt=positive_prompt,
         style=positive_prompt),
    Node('sdxl_denoise_latents', 'denoise_latents', is_intermediate=True, cfg_rescale_multiplier=0.5, cfg_scale=7.5,
         denoising_end=1, denoising_start=0, scheduler='dpmpp_2m', steps=42),
    Node('sdxl_denoise_latents', 'denoise_latents', is_intermediate=True, cfg_rescale_multiplier=0.5, cfg_scale=7.5,
         denoising_end=1, denoising_start=0, scheduler='dpmpp_2m', steps=42),
    Node('sdxl_model_loader', 'sdxl_model_loader', is_intermediate=True,
         model={'base_model': 'sdxl', 'model_name': 'ponyDiffusionV6XL_v6StartWithThisOne', 'model_type': 'main'}),
    Node('vae_loader', 'vae_loader', is_intermediate=True,
         vae_model={'base_model': 'sdxl', 'model_name': 'sdxl-1-0-vae-fix'}),
]

organic_edges = [
    Edge('conditioning', 'positive_conditioning', 'positive_conditioning', 'sdxl_denoise_latents'),
    Edge('conditioning', 'negative_conditioning', 'negative_conditioning', 'sdxl_denoise_latents'),
    Edge('noise', 'noise', 'noise', 'sdxl_denoise_latents'),
    Edge('latents', 'sdxl_denoise_latents', 'latents', 'latents_to_image'),
    Edge('metadata', 'core_metadata', 'metadata', 'latents_to_image'),
    Edge('vae', 'vae_loader', 'vae', 'latents_to_image'),
    Edge('unet', 'sdxl_model_loader', 'unet', 'lora_loader_add-detail-xl'),
    Edge('clip', 'sdxl_model_loader', 'clip', 'lora_loader_add-detail-xl'),
    Edge('clip2', 'sdxl_model_loader', 'clip2', 'lora_loader_add-detail-xl'),
    Edge('unet', 'lora_loader_add-detail-xl', 'unet', 'lora_loader_SueYuu_Style_Pony_XL'),
    Edge('clip', 'lora_loader_add-detail-xl', 'clip', 'lora_loader_SueYuu_Style_Pony_XL'),
    Edge('clip2', 'lora_loader_add-detail-xl', 'clip2', 'lora_loader_SueYuu_Style_Pony_XL'),
    Edge('unet', 'lora_loader_SueYuu_Style_Pony_XL', 'unet', 'lora_loader_Diathorn_PDXL'),
    Edge('clip', 'lora_loader_SueYuu_Style_Pony_XL', 'clip', 'lora_loader_Diathorn_PDXL'),
    Edge('clip2', 'lora_loader_SueYuu_Style_Pony_XL', 'clip2', 'lora_loader_Diathorn_PDXL'),
    Edge('unet', 'lora_loader_Diathorn_PDXL', 'unet', 'lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL'),
    Edge('clip', 'lora_loader_Diathorn_PDXL', 'clip', 'lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL'),
    Edge('clip2', 'lora_loader_Diathorn_PDXL', 'clip2', 'lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL'),
    Edge('unet', 'lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL', 'unet',
         'lora_loader_cutesexyrobutts_style_xl_goofy'),
    Edge('clip', 'lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL', 'clip',
         'lora_loader_cutesexyrobutts_style_xl_goofy'),
    Edge('clip2', 'lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL', 'clip2',
         'lora_loader_cutesexyrobutts_style_xl_goofy'),
    Edge('unet', 'lora_loader_cutesexyrobutts_style_xl_goofy', 'unet', 'sdxl_denoise_latents'),
    Edge('clip', 'lora_loader_cutesexyrobutts_style_xl_goofy', 'clip', 'positive_conditioning'),
    Edge('clip', 'lora_loader_cutesexyrobutts_style_xl_goofy', 'clip', 'negative_conditioning'),
    Edge('clip2', 'lora_loader_cutesexyrobutts_style_xl_goofy', 'clip2', 'positive_conditioning'),
    Edge('clip2', 'lora_loader_cutesexyrobutts_style_xl_goofy', 'clip2', 'negative_conditioning'),
    Edge('image', 'latents_to_image', 'image', 'linear_ui_output')
]

graph = Graph('sdxl_text_to_image_graph', organic_nodes, organic_edges)
batch = Batch(organic_data, graph, runs=1)
synthetic_post_data = PostData(batch, prepend=False)

if __name__ == "__main__":
    url = 'http://192.168.1.121:9090/api/v1/queue/default/enqueue_batch'
    with open('var/mvp1.json', 'w') as f:
        json.dump(synthetic_post_data.json, f, indent=2)
    response = requests.post(url, json=synthetic_post_data.json)
    print(response)
