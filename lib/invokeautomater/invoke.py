from typing import Union

import requests

base_url = 'http://192.168.1.121:9090/api/v2'
enqueue_url = f'{base_url}/queue/default/enqueue_batch'
default_queue_url = f'{base_url}/queue/default'
models_url = f'{base_url}/models/'


class ResponseJson:
    def __init__(self, response):
        self.data = response.json()

    def __repr__(self):
        return str(self)

    def __str__(self):
        return str(self.json)

    @property
    def json(self):
        return self.data


def handled_call(url, *args, method='GET', **kwargs) -> Union[ResponseJson, str]:
    try:
        response = requests.request(*args, url=url, method=method, **kwargs)
        if response.status_code < 200:
            # 1xx status codes are very rare
            print(response.text)
        elif response.status_code < 300:
            # 2xx status codes are good
            return ResponseJson(response)
        elif response.status_code < 400:
            return response.text
        elif response.status_code < 500:
            return response.text
        else:
            return response.text


    except Exception as e:
        print("Unhandled Exception:\n", e)


def list_models(model_type='', base_model='sdxl'):
    response_data = handled_call(models_url, params={'model_type': model_type, 'base_model': base_model})
    return response_data


def list_sdxl_loras():
    # Get the list of models of type 'lora' and base model 'sdxl'
    list_models_response = list_models(model_type='lora', base_model='sdxl')
    models = list_models_response.json['models']

    # Create an empty list to store the filtered models
    filtered_models = []

    # Iterate over each model in the list of models
    for model in models:
        # Check if the base model of the current model is 'sdxl'
        if model['base'] == 'sdxl':
            # If it matches, add the model to the filtered list
            filtered_models.append(model)

    # Return the filtered list of models
    return filtered_models


if __name__ == "__main__":
    for lora in list_sdxl_loras():
        print(lora)
