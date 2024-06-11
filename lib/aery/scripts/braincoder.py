from tqdm import tqdm

from lib.tools.file_tools.files import make_path_exist, relative_project_temp_path, quickwrite

if __name__ == "__main__":
    directory_path = make_path_exist(relative_project_temp_path(), 'brains')
    num_brains_to_mint = 120
    brain_ids = []
    for i in tqdm(range(num_brains_to_mint)):
        # try:
        #     quickwrite(chaos_helper, f'{chaos_helper.name}.pkl', directory_path=directory_path)
        #     brain_ids.append(chaos_helper.brain_id)
        # except NameError as e:
        from lib.aery.brainiac.factory import BrainFactory

        # print("Starting from scratch")
        chaos = BrainFactory(number_of_brains=1)[0]
        quickwrite(chaos, f'{chaos.name}.pkl', directory_path=directory_path)
        brain_ids.append(chaos.brain_id)
    print(brain_ids)
