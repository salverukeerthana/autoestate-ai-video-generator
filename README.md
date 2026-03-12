# AutoEstate AI Video Generator

An automated AI pipeline that generates short real-estate marketing videos from property images.
The system automatically creates cinematic prompts using a language model and then generates 5-second vertical videos with simulated camera movements.

This project was developed to demonstrate an automated workflow where **AI generates the prompt and feeds it directly into the video generation system**, without manual prompt editing.

---

# Project Overview

Real estate platforms often require engaging video previews of property listings. Creating these videos manually can be time-consuming.

This project automates the process by:

1. Taking real estate images as input
2. Using an AI model to generate cinematic prompts automatically
3. Simulating camera movements such as orbital, dolly, and truck
4. Producing short marketing videos suitable for vertical platforms

---

# System Architecture

Image Input
↓
AI Prompt Generator (Gemini Model)
↓
Generated Cinematic Prompt
↓
Video Generator with Camera Motion Simulation
↓
5-Second Vertical Video (9:16)

---

# Features

* Automated prompt generation using an AI model
* No manual prompt editing
* Simulated cinematic camera movements
* 5-second vertical video generation (9:16)
* Supports multiple real estate scenes
* Prevents hallucinated architecture (only uses original images)

---

# Camera Movements Implemented

| Video | Camera Movement                              |
| ----- | -------------------------------------------- |
| 1     | Orbital (horizontal shift + zoom simulation) |
| 2     | Dolly In + Pan                               |
| 3     | Truck Right                                  |
| 4     | Tilt                                         |
| 5     | Slow Zoom                                    |

These movements simulate real estate cinematography while preserving the original scene.

---

# Aspect Ratio Handling

Many property images are horizontal.
The system converts them into **vertical (9:16) format** by intelligently cropping and resizing frames so the important focal area remains visible.

Final resolution:

1080 × 1920

---

# Hallucination Prevention

The system **does not generate new architectural elements**.

Instead it:

* Crops the original image
* Applies pan, zoom, or shift transformations
* Uses only the existing image content

This ensures architectural realism.

---

# Tech Stack

Programming Language:

* Python

Libraries:

* google-generativeai
* moviepy
* pillow
* numpy
* python-dotenv

AI Model:

* Gemini Flash (for automated prompt generation)

---

# Project Structure

AutoEstate-AI-Video-Generator
│
├── main_pipeline.py
├── prompt_generator.py
├── video_generator.py
├── .env
│
├── images/
│   ├── livingroom.jpg
│   ├── kitchen.jpg
│   ├── bedroom.jpg
│   ├── bathroom.jpg
│   └── balcony.jpg
│
└── outputs/
├── video1_orbital.mp4
├── video2_dolly_pan.mp4
├── video3_truck.mp4
├── video4_tilt.mp4
└── video5_zoom.mp4

---

# Installation

Clone the repository:

git clone https://github.com/your-username/autoestate-ai-video-generator.git

cd autoestate-ai-video-generator

Create a virtual environment:

python -m venv .venv

Activate the environment:

Windows:
.venv\Scripts\activate

Install dependencies:

pip install google-generativeai moviepy pillow numpy python-dotenv

---

# API Key Setup

Create a `.env` file in the project root:

GOOGLE_API_KEY=your_api_key_here

The key is used for automated prompt generation.

---

# Running the Project

Activate the virtual environment:

.venv\Scripts\activate

Run the pipeline:

python main_pipeline.py

The system will generate five videos automatically and save them in the `outputs` folder.

---

# Example Output

Five generated videos:

video1_orbital.mp4
video2_dolly_pan.mp4
video3_truck.mp4
video4_tilt.mp4
video5_zoom.mp4

Each video:

* Duration ≈ 5 seconds
* Vertical format (9:16)
* Simulated cinematic motion

---

# Future Improvements

Possible improvements include:

* Real AI video generation models
* More realistic orbital camera simulation
* Automatic scene detection
* Object-aware cropping
* Real estate listing integration

---

# License

This project is for educational and demonstration purposes.
