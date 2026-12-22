
import cv2
import mediapipe as mp
import time

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Load hand detection model
base_options = python.BaseOptions(
    model_asset_path="hand_landmarker.task"
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2
)

# Create hand detector
with vision.HandLandmarker.create_from_options(options) as detector:

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Camera not detected!")
        exit()

    print("Camera started successfully!")

    connections = [
        (0, 1), (1, 2), (2, 3), (3, 4),
        (0, 5), (5, 6), (6, 7), (7, 8),
        (5, 9), (9, 10), (10, 11), (11, 12),
        (9, 13), (13, 14), (14, 15), (15, 16),
        (13, 17), (17, 18), (18, 19), (19, 20),
        (0, 17)
    ]

    while True:

        success, frame = cap.read()

        if not success:
            print("Cannot read camera")
            break

        frame = cv2.flip(frame, 1)

        rgb_frame = cv2.cvtColor(
            frame, cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        timestamp = time.monotonic_ns() // 1_000_000

        result = detector.detect_for_video(
            mp_image, timestamp
        )

        if result.hand_landmarks:

            for hand_index, hand in enumerate(result.hand_landmarks):

                points = []

                for landmark in hand:

                    x = int(landmark.x * frame.shape[1])
                    y = int(landmark.y * frame.shape[0])

                    points.append((x, y))

                    cv2.circle(
                        frame, (x, y), 5,
                        (0, 255, 0), -1
                    )

                # Count raised fingers
                finger_tips = [8, 12, 16, 20]
                finger_pips = [6, 10, 14, 18]

            
        
                finger_count = 0

                # Count four fingers
                finger_tips = [8, 12, 16, 20]
                finger_pips = [6, 10, 14, 18]

                for tip, pip in zip(finger_tips, finger_pips):
                    if hand[tip].y < hand[pip].y:
                        finger_count += 1

                # Detect thumb
                thumb_distance = (
                    (hand[4].x - hand[5].x) ** 2 +
                    (hand[4].y - hand[5].y) ** 2
                ) ** 0.5

                palm_size = (
                    (hand[0].x - hand[9].x) ** 2 +
                    (hand[0].y - hand[9].y) ** 2
                ) ** 0.5

                if thumb_distance > 0.5 * palm_size:
                    finger_count += 1
                gesture_names = {
                     0: "Fist",
                     1: "One",
                     2: "Two",
                     3: "Three",
                     4: "Four",
                     5: "Five"
                }

                gesture = gesture_names.get(
                finger_count, "Unknown"
                
                )

                # Display finger count
                cv2.putText(
                    frame,
                    f"Gesture: {gesture}",
                    (20, 85),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 255),
                    2
                )

                for start, end in connections:

                    cv2.line(
                        frame,
                        points[start],
                        points[end],
                        (255, 0, 0), 2
                    )

            cv2.putText(
                frame,
                "Hand Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.imshow("Hand Gesture Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
