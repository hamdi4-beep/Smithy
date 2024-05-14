from PIL import Image, ImageDraw

from lib.tools.standard import *


class WaveSimulator:
    def __init__(self, sample_frequency=24, n_points=5096, num_frames=10_000):
        self.sample_frequency = sample_frequency
        self.n_points = n_points
        self.radius = 2
        self.offset = 100
        self.num_frames = num_frames
        self.frame = 0
        self.color = (chaos_helper.randint(0, 255), chaos_helper.randint(0, 255), chaos_helper.randint(0, 255))
        print("color", self.color)

        # Pre-calculate the cosine and sine values
        self.cos_vals = [np.cos(2 * np.pi * i / self.n_points) for i in range(self.n_points)]
        self.sin_vals = [np.sin(2 * np.pi * i / self.n_points) for i in range(self.n_points)]

        self.t, self.wave = self.generate_wave()
        self.scale = 512 / max(self.wave)

        self.center_x, self.center_y = None, None
        self.image = None
        self.draw = None
        self.fig_directory = make_path_exist(relative_project_temp_path(), 'kankei_force_simulation', f'waveforms',
                                             chaos_helper.name)

    def generate_wave(self):
        sec = self.num_frames / self.sample_frequency
        last_wave = np.zeros(int(sec * self.sample_frequency))
        for i in range(1, len(last_wave)):
            next_value = chaos_helper.wave_function(last_wave[i - 1])
            last_wave[i] = abs(next_value - last_wave[i - 1])
        last_wave = last_wave.astype(np.int16)
        t = np.arange(len(last_wave))
        return t, last_wave

    def save_image(self):
        num = str(self.frame).zfill(4)
        fig_filename = f'image{num}.png'
        fig_filepath = os.path.join(self.fig_directory, fig_filename)
        self.image.save(fig_filepath)
        # print(f'Saved figure to {fig_filepath}')

    def draw_frame(self):
        points = [(self.center_x + self.cos_vals[i] * abs(
            self.wave[(self.frame * self.n_points + i) % len(self.wave)]) * self.scale,
                   self.center_y + self.sin_vals[i] * abs(
                       self.wave[(self.frame * self.n_points + i) % len(self.wave)]) * self.scale
                   ) for i in range(self.n_points)]
        for point in points:
            self.draw.ellipse(
                (point[0] - self.radius, point[1] - self.radius, point[0] + self.radius, point[1] + self.radius),
                fill=self.color)

    def run(self):
        self.image = Image.new('RGB', (5000, 5000), (255, 255, 255))
        self.draw = ImageDraw.Draw(self.image)

        self.center_x, self.center_y = self.image.size[0] // 2, self.image.size[1] // 2

        for self.frame in tqdm(range(self.num_frames)):
            self.draw_frame()
            self.save_image()
            self.image = Image.new('RGB', (1000, 1000), (255, 255, 255))
            self.draw = ImageDraw.Draw(self.image)


if __name__ == "__main__":
    simulator = WaveSimulator()
    simulator.run()
