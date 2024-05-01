import numpy as np
import pyaudio
import scipy.io.wavfile as wavfile
from pydub import AudioSegment

from lib.tools.standard import *

SAMPLE_FREQUENCY = 44100  # Frequency of the samples (standard)


def generate_wave():
    freq = 440  # Frequency, in cycles per second, or Hertz
    sec = 1  # seconds of the signal
    t = np.arange(sec * SAMPLE_FREQUENCY)  # Time array
    wave = chaos_helper.wave_function(t)
    wave = wave.astype(np.int16)
    return t, wave


def plot_waveform(t, wave):
    t_small = t[:int(0.0011 * SAMPLE_FREQUENCY)]  # Take the first 0.01 second
    wave_small = wave[:int(0.0011 * SAMPLE_FREQUENCY)]  # Take the first 0.01 second

    # Plot the waveform
    plt.figure(figsize=(10, 4))
    plt.plot(t_small, wave_small, label="Amplitude")
    plt.title(f"Waveform of {brain_id}")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.legend()
    fig_directory = make_path_exist(relative_project_temp_path(), 'posters', 'waveforms')
    fig_filename = f'Waveform-{brain_id}.png'
    fig_filepath = os.path.join(fig_directory, fig_filename)
    plt.savefig(fig_filepath, format='png', bbox_inches='tight', dpi=300)
    print(f'Saved figure to {fig_filepath}')


def play_audio(audio):
    p = pyaudio.PyAudio()
    stream = p.open(format=p.get_format_from_width(audio.sample_width),
                    channels=audio.channels,
                    rate=audio.frame_rate,
                    output=True)
    stream.write(audio.raw_data)


if __name__ == "__main__":
    continue_playing = 'y'

    t, waveform = generate_wave()
    small_t = np.arange(1 * 44100)  # Time array
    wave = chaos_helper.wave_function(t)
    small_waveform = wave.astype(np.int16)
    plot_waveform(small_t, small_waveform)

    audio = AudioSegment(
        waveform.tobytes(),
        sample_width=2,
        frame_rate=44100,
        channels=1
    )

    play_audio(audio)

    audible = input("Did you hear something? (y/N)")
    while 'y' not in audible:
        t, waveform = generate_wave()
        small_t = np.arange(1 * 44100)  # Time array
        wave = chaos_helper.wave_function(t)
        small_waveform = wave.astype(np.int16)
        plot_waveform(small_t, small_waveform)

        audio = AudioSegment(
            waveform.tobytes(),
            sample_width=2,
            frame_rate=44100,
            channels=1
        )

        play_audio(audio)
        audible = input("Did you hear something? (y/N)")

    path = make_path_exist(relative_project_temp_path(), 'wav')
    scaled = np.int16(wave / np.max(np.abs(wave)) * 32767)
    wavfile.write(os.path.join(path, f'{brain_id}.wav'), 44100, scaled)
