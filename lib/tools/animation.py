import os
import subprocess

import lib.tools.files as file_tools
from lib.kaizen.decorators.kaizenify import kaizenify


class AnimationWriter:
    def __init__(self, input_folder, input_framerate=24, output_framerate=30):
        """
        Initialize the ImageConverter.

        :param input_folder: Folder containing sequentially named PNG images.
        :param framerate: Frame rate for the conversions.
        """
        self.input_folder = input_folder
        self.input_framerate = input_framerate
        self.output_framerate = output_framerate

    @kaizenify
    def to_mp4(self, output_file):
        """
        Convert the images in the input folder to a MP4 video file.

        :param output_file: Path to the output MP4 file.
        """
        command = [
            'ffmpeg',
            '-framerate', str(self.input_framerate),  # Frame rate
            '-i', os.path.join(self.input_folder, '%03d.png'),  # Input path pattern, expects 3-digit numbers
            '-c:v', 'libx264',  # Video codec
            '-r', str(self.output_framerate),  # Output frame rate
            '-pix_fmt', 'yuv420p',  # Pixel format
            output_file  # Output file
        ]
        subprocess.run(command, check=True)
        print(f"Video created at {output_file}")

    @kaizenify
    def to_gif(self, output_file):
        """
        Convert the images in the input folder to a GIF file.

        :param output_file: Path to the output GIF file.
        """
        command = [
            'ffmpeg',
            '-framerate', str(self.input_framerate),  # Frame rate
            '-i', os.path.join(self.input_folder, '%03d.png'),  # Input path pattern
            '-vf', 'scale=320:-1:flags=lanczos',  # Scale and use Lanczos filter
            '-gifflags', '+transdiff',  # GIF options
            '-y_coordinate', output_file  # Output file
        ]
        subprocess.run(command, check=True)
        print(f"GIF created at {output_file}")


if __name__ == '__main__':
    DEBUG = True
    # File Operations
    file_tools.change_to_project_root()
    simulation_image_folder = 'tmp\\simulation'
    output_folder = os.path.join('tmp', 'animations')
    file_tools.upsert_path(output_folder)

    # Object Setup
    converter = AnimationWriter(simulation_image_folder)

    # Debugging
    # cli_tools.dprint(os.getenv('PATH',).split(';'),  is_json=True)

    # Imperative Operations
    converter.to_mp4(os.path.join(output_folder, 'output_video.mp4'))
    converter.to_gif(os.path.join(output_folder, 'output_gif.gif'))
