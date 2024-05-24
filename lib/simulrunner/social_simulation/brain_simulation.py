from lib.aery.friendsters.friendster_factory import FriendsterFactory
from lib.kankei.kankei import Kankei
from lib.tools.standard import *

if __name__ == "__main__":
    change_to_project_root()  # Adjust to your project's directory structure needs
    directory = "../../Obsidian"  # Example directory for friendster data
    print(os.listdir(directory))

    kankei = Kankei(image_directory='forced_social_network1')  # Initialize Kankei with a directory for visualization

    try:
        # raise ValueError(
        #     "Intentional Failure: Loading results in null valued particles which don't move")  # Force a reload of the network
        kankei.load()  # Attempt to load an existing network
        friendsters = [data['friendster'] for node, data in kankei.network.nodes(data=True)]
        print(f'Loaded Kankei with {len(kankei.network.nodes())} nodes and {len(kankei.network.edges())} edges')
    except Exception as e:
        print(f"Error loading Kankei: {e}")
        brain_factory = BrainFactory(number_of_brains=2400)  # Reduced number for testing
        friendster_factory = FriendsterFactory(directory, brain_factory)
        friendsters = list(friendster_factory)  # Generate friendsters
        kankei.create_network(friendsters)  # Create the network if not loadable
        kankei.save()
