import cv2
import time
import webbrowser
from deepface import DeepFace

# =========================
# CONFIG

YOUTUBE_URL = "https://www.youtube.com/watch?v=PppkNH3bKV4&list=RDPppkNH3bKV4&start_radio=1"
ROBLOX_URL = "https://www.roblox.com/home"

CAMERA_INDEX = 0

CHECK_EVERY_N_FRAMES = 3     # analyze every N frames
CONSISTENT_FRAMES = 6        # same emotion required
COOLDOWN_SECONDS = 12        # prevent spam
MIN_FACE_SIZE = 80           # ignore tiny faces


# ACTIONS

def open_youtube():
    webbrowser.open(YOUTUBE_URL)

def open_roblox():
    webbrowser.open(ROBLOX_URL)


# MAIN

def main():
    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        raise RuntimeError("❌ Webcam not detected")

    last_action_time = 0
    streak_emotion = None
    streak_count = 0
    frame_count = 0

    print(" Emotion control started")
    print(" sad  → YouTube")
    print(" happy → Roblox")
    print("Press Q to quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        display = frame.copy()

        emotion = None
        confidence = None

        if frame_count % CHECK_EVERY_N_FRAMES == 0:
            try:
                result = DeepFace.analyze(
                    img_path=frame,
                    actions=["emotion"],
                    enforce_detection=False,
                    detector_backend="opencv"
                )

                if isinstance(result, list):
                    result = result[0]

                region = result.get("region", {})
                w = region.get("w", 0)
                h = region.get("h", 0)

                if w >= MIN_FACE_SIZE and h >= MIN_FACE_SIZE:
                    emotion = result["dominant_emotion"]
                    confidence = result["emotion"][emotion]

                    x = region.get("x", 0)
                    y = region.get("y", 0)
                    cv2.rectangle(display, (x, y), (x+w, y+h), (0, 255, 0), 2)

            except Exception:
                emotion = None

            # ===== emotion streak logic =====
            if emotion == streak_emotion:
                streak_count += 1
            else:
                streak_emotion = emotion
                streak_count = 1

            # ===== trigger action =====
            now = time.time()
            if (
                streak_emotion in ["sad", "happy"]
                and streak_count >= CONSISTENT_FRAMES
                and (now - last_action_time) > COOLDOWN_SECONDS
            ):
                if streak_emotion == "sad":
                    print("sad detected → opening YouTube")
                    open_youtube()
                elif streak_emotion == "happy":
                    print("HAPPY detected → opening Roblox")

                    open_roblox()

                last_action_time = now

#ui
        cv2.putText(
            display,
            "Emotion Control (Q to quit)",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        if streak_emotion:
            text = f"{streak_emotion}  {streak_count}/{CONSISTENT_FRAMES}"
            if confidence:
                text += f"  {confidence:.1f}%"
            cv2.putText(
                display,
                text,
                (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

        cv2.imshow("Emotion Control", display)

        if cv2.waitKey(1) & 0xFF in [ord("q"), ord("Q")]:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
