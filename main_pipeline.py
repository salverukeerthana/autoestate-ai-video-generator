import os
from prompt_generator import generate_prompt
from video_generator import generate_video

os.makedirs("outputs", exist_ok=True)

video_tasks = [

    {
        "room": "living room",
        "movement": "orbital",
        "image": "images/livingroom.jpg",
        "output": "outputs/video1_orbital.mp4"
    },

    {
        "room": "kitchen",
        "movement": "dolly_pan",
        "image": "images/kitchen.jpg",
        "output": "outputs/video2_dolly_pan.mp4"
    },

    {
        "room": "bedroom",
        "movement": "truck",
        "image": "images/bedroom.jpg",
        "output": "outputs/video3_truck.mp4"
    },

    {
        "room": "bathroom",
        "movement": "tilt",
        "image": "images/bathroom.jpg",
        "output": "outputs/video4_tilt.mp4"
    },

    {
        "room": "balcony",
        "movement": "zoom",
        "image": "images/balcony.jpg",
        "output": "outputs/video5_zoom.mp4"
    }
]

print("Starting AutoEstate AI Video Generation Pipeline...\n")

for task in video_tasks:

    room = task["room"]
    movement = task["movement"]
    image_path = task["image"]
    output_path = task["output"]

    print(f"Processing: {room} | Movement: {movement}")

    prompt = generate_prompt(room, movement)

    generate_video(image_path, prompt, output_path, movement)

    print(f"Video saved to: {output_path}")
    print("-" * 50)

print("\nAll videos generated successfully!")