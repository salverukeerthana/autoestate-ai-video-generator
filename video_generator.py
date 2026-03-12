from moviepy.video.io.ImageSequenceClip import ImageSequenceClip
from PIL import Image
import numpy as np
import os


def generate_video(image_path, prompt, output_path, movement):

    print("\nPrompt used:")
    print(prompt)

    img = Image.open(image_path).convert("RGB")

    width, height = img.size

    frames = []
    total_frames = 30

    for i in range(total_frames):

        if movement == "orbital":
            scale = 1 + i * 0.01
            new_w = int(width / scale)
            new_h = int(height / scale)

            left = int((width - new_w) / 2 + i * 2)
            top = int((height - new_h) / 2)

        elif movement == "dolly_pan":
            scale = 1 + i * 0.02
            new_w = int(width / scale)
            new_h = int(height / scale)

            left = int((width - new_w) / 2 + i * 3)
            top = int((height - new_h) / 2)

        elif movement == "truck":
            new_w = int(width * 0.9)
            new_h = int(height * 0.9)

            left = int(i * 4)
            top = int((height - new_h) / 2)

        elif movement == "tilt":
            new_w = int(width * 0.9)
            new_h = int(height * 0.9)

            left = int((width - new_w) / 2)
            top = int(i * 3)

        else:
            scale = 1 + i * 0.01
            new_w = int(width / scale)
            new_h = int(height / scale)

            left = int((width - new_w) / 2)
            top = int((height - new_h) / 2)

        cropped = img.crop((left, top, left + new_w, top + new_h))

        # convert to vertical 9:16 format
        frame = cropped.resize((1080, 1920))

        frames.append(np.array(frame))

    clip = ImageSequenceClip(frames, fps=6)

    os.makedirs("outputs", exist_ok=True)

    clip.write_videofile(output_path, codec="libx264")

    return output_path