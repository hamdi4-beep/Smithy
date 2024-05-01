import os
import wave

import numpy as np
import pyaudio

from lib.tools.standard import *


class AudioProcessor:
    def __init__(self, chunk=1024, audio_format=pyaudio.paInt16, channels=1, rate=44100, output='output.wav'):
        self.max_lines = 50
        self.chunk = chunk
        self.audio_format = audio_format
        self.channels = channels
        self.rate = rate
        self.frames = []
        self.py_audio = pyaudio.PyAudio()
        self.wav_output_filename = output

        self.player = self.py_audio.open(format=self.audio_format,
                                         channels=self.channels,
                                         rate=self.rate,
                                         output=True,
                                         frames_per_buffer=self.chunk)

        self.record_stream = self.py_audio.open(format=self.audio_format,
                                                channels=self.channels,
                                                rate=self.rate,
                                                input=True,
                                                frames_per_buffer=self.chunk)

        self.last_output = None

    def check_luck(self):
        if self.last_output is not None:
            luck = chaos_helper.randint(0, abs(sum(self.last_output) - 1))
            print(f'Luck: {luck}')
            return luck
        else:
            print('Last output is None, cannot select a random value.')
            return None

    def process_audio(self):
        print("* recording")
        lines = 0
        filename = f'luck{chaos_helper.randint(0, 10)}.log'
        while lines < self.chunk:
            data = self.record_stream.read(self.chunk)
            int_data = np.frombuffer(data, dtype=np.int16)
            if self.last_output is not None:
                chaos_helper.evaluate(int_data)
                difference = chaos_helper.wave_function(self.last_output).astype(np.int16)
                output = int_data - difference
            else:
                difference = chaos_helper.wave_function(int_data).astype(np.int16)
                output = int_data - difference
            self.last_output = output

            luck = self.check_luck()
            quickwrite(f'{luck}\n',
                       directory_path=make_path_exist(relative_project_temp_path(), 'luck', ),
                       filename=filename,
                       append=True)

            lines += 1

            if lines >= self.max_lines:
                lines = 0
                filename = f'luck{chaos_helper.randint(0, 10)}.log'

        return output

    def save(self):
        # Save wave file
        path = make_path_exist(relative_project_temp_path(), 'wav')
        current_time = datetime.datetime.now().strftime(not_isoformat)
        filename = f'{self.wav_output_filename}-{current_time}.wav'
        filepath = os.path.join(path, filename)
        wf = wave.open(filepath, 'wb')
        wf.setnchannels(self.channels)
        wf.setsampwidth(self.py_audio.get_sample_size(self.audio_format))
        wf.setframerate(self.rate)
        wf.writeframes(b''.join(self.frames))
        wf.close()

    def stop(self):
        self.record_stream.stop_stream()
        self.record_stream.close()
        self.player.close()
        self.py_audio.terminate()

    def run(self):
        try:
            self.process_audio()
        except KeyboardInterrupt:
            print('Ending Recording')
        finally:
            self.stop()


if __name__ == "__main__":
    # Initialize a new AudioProcessor
    audio_processor = AudioProcessor()
    audio_processor.run()
