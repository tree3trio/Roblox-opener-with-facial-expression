# Emotion Control Launcher (DeepFace + OpenCV)

Use your webcam + **DeepFace emotion detection** to open websites based on your facial emotion.

- **sad**  → opens YouTube
- **happy** → opens Roblox

Includes streak checking + cooldown to reduce false triggers.

---

## Features
✅ Webcam emotion detection (DeepFace)  
✅ Checks emotion every N frames (performance-friendly)  
✅ Requires consistent emotion for multiple checks (stability)  
✅ Cooldown timer to prevent spam opening tabs  
✅ Ignores tiny / far faces (min face size)  
✅ On-screen UI showing emotion streak + confidence  

---

## How It Works

1. Captures webcam frames using OpenCV  
2. Every `CHECK_EVERY_N_FRAMES`, runs:
   - `DeepFace.analyze(..., actions=["emotion"])`
3. If a detected face is big enough (`MIN_FACE_SIZE`), it records:
   - `dominant_emotion`
   - emotion confidence %
4. It counts a **streak** of the same emotion.
5. If streak reaches `CONSISTENT_FRAMES` and cooldown passed → triggers action.

---

## Configuration

Edit these values at the top:

```py
YOUTUBE_URL = "https://www.youtube.com/watch?v=..."
ROBLOX_URL  = "https://www.roblox.com/home"

CAMERA_INDEX = 0

CHECK_EVERY_N_FRAMES = 3
CONSISTENT_FRAMES    = 6
COOLDOWN_SECONDS     = 12
MIN_FACE_SIZE        = 80
