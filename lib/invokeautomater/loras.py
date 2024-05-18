from lib.invokeautomater.constants import base_model
from lib.invokeautomater.custom_types import Edge, Node
from lib.invokeautomater.invoke import list_sdxl_loras

lora_list = [(x['name'], x['hash'], x['key']) for x in list_sdxl_loras()]

lora_nodes = [
    Node('lora_loader_add-detail-xl', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': base_model, 'model_name': 'add-detail-xl'}, weight=1.13),
    Node('lora_loader_SueYuu_Style_Pony_XL', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': base_model, 'model_name': 'SueYuu_Style_Pony_XL'}, weight=0.75),
    Node('lora_loader_Diathorn_PDXL', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': base_model, 'model_name': 'Diathorn_PDXL'}, weight=0.75),
    Node('lora_loader_Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': base_model, 'model_name': 'Smooth Style 2 SDXL_LoRA_Pony Diffusion V6 XL'}, weight=0.75),
    Node('lora_loader_cutesexyrobutts_style_xl_goofy', 'sdxl_lora_loader', is_intermediate=True,
         lora={'base_model': base_model, 'model_name': 'cutesexyrobutts_style_xl_goofy'}, weight=0.75),
]

lora_edges = [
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
    Edge('clip2', 'lora_loader_cutesexyrobutts_style_xl_goofy', 'clip2', 'negative_conditioning')
]
