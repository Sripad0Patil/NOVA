import pvporcupine
import pyaudio
import struct
import os

def get_mic_index(mic_name="Microphone Array (Realtek(R) Audio)"):
    """ Dynamically find the correct microphone index """
    audio = pyaudio.PyAudio()
    print("\nAvailable Microphones:")

    for i in range(audio.get_device_count()):
        device_info = audio.get_device_info_by_index(i)
        print(f"Index {i}: {device_info['name']}")  # Print mic list
        if mic_name in device_info["name"]:
            print(f"Using Microphone: {device_info['name']} (Index {i})\n")
            return i
        
    print("⚠️ Microphone not found! Check the mic name.")
    return None  # Return None if not found


def detect_wake_word():
    try:
        ACCESS_KEY = "1p95jPr3LAPeavcEeCl9wYXjDckVP59izAqdhDPdSEPyuCg6XAPfYQ==" 
        if not ACCESS_KEY or ACCESS_KEY.strip() == "":
            raise ValueError("Missing Porcupine access key! Set it as an environment variable.")

        mic_index = get_mic_index()
        if mic_index is None:
            raise ValueError("Microphone not found! Check `get_mic_index()`.")

        print("✅ Access Key Loaded Successfully")
        print(f"✅ Using Microphone Index: {mic_index}")

        # porcupine = pvporcupine.create(
        #     access_key=ACCESS_KEY,
        #     keyword_paths=['C:\\Users\\appup\\Desktop\\Nebula_en_windows_v3_0_0\\Nebula_en_windows_v3_0_0.ppn']
        # )
        porcupine = pvporcupine.create(
            access_key=ACCESS_KEY,
            keywords=["jarvis", "computer"]  # Use Porcupine's built-in words
        )


        print("✅ Porcupine Initialized Successfully")

        audio = pyaudio.PyAudio()
        stream = audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=porcupine.sample_rate,
            input=True,
            input_device_index=mic_index,  
            frames_per_buffer=porcupine.frame_length
        )

        print("🎤 Listening for wake word...")

        while True:
            try:
                pcm_data = stream.read(porcupine.frame_length, exception_on_overflow=False)
                if len(pcm_data) != 2 * porcupine.frame_length:
                    print("⚠️ Received incomplete audio frame, skipping...")
                    continue
                
                pcm = struct.unpack_from("h" * porcupine.frame_length, pcm_data)


                print(f"📊 PCM Data: {pcm[:5]} ...")  # Print first 5 values for debugging

                if porcupine.process(pcm) >= 0:
                    print("✅ Wake word detected!")
                    return True

            except Exception as e:
                print("⚠️ Audio error:", e)
                continue



    except Exception as e:
        import traceback
        print("Error initializing Porcupine:")
        traceback.print_exc()

if __name__ == "__main__":
    detect_wake_word()