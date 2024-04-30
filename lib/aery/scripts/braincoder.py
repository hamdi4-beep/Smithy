from lib.aery.emotions.self_esteem import rock_star
from lib.tools.standard import *

if __name__ == "__main__":
    change_to_project_root()
    num_brains_to_mint = 12
    brain_ids = []
    for i in tqdm(range(num_brains_to_mint)):
        try:
            alphanumeric = string.ascii_uppercase + string.ascii_letters
            brain_id = ''.join([x for x in chaos_helper.samples(alphanumeric, num_samples=4)])
            chaos_helper.name = brain_id
            quickwrite(chaos_helper, f'brian-{brain_id}.pkl', directory_path='tmp/brains/')
        except NameError as e:
            from lib.aery.brainiac.factory import BrainFactory
            print("chaos_helper is not defined, starting from scratch")
            chaos = BrainFactory(number_of_brains=1)[0]
            alphanumeric = string.ascii_uppercase+string.ascii_letters
            brain_id = ''.join([x for x in chaos.samples(alphanumeric, num_samples=4)])
            chaos.name = brain_id
            quickwrite(chaos, f'brian-{brain_id}.pkl', directory_path='tmp/brains/')
        brain_ids.append(brain_id)
    dprint(brain_ids)

