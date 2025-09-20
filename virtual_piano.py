import cv2
import mediapipe as mp
import pygame
import os
pygame.mixer.init()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

# Load piano note sounds
NOTE_NAMES = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
piano_notes = {}
try:
    for note in NOTE_NAMES:
        sound_path = os.path.join('sounds', f'{note}.wav')
        piano_notes[note] = pygame.mixer.Sound(sound_path)
except FileNotFoundError:
    print("Error: 'sounds' folder with .wav files not found.")
    exit()

# Define piano key size and positions
keys = []
KEY_WIDTH = 80
KEY_HEIGHT = 300
for i, note in enumerate(NOTE_NAMES):
    keys.append([(i * KEY_WIDTH, 0, KEY_WIDTH, KEY_HEIGHT), note])

# Start webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Cannot open camera.")
    exit()

# List to prevent re-playing a note that is held down
last_played_notes = []

print("Virtual Piano is running. Press 'q' to quit.")

# --- Main Loop ---
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)

    current_hovered_notes = []

    # Draw the base piano keys first
    for key_rect, note in keys:
        x, y, w, h = key_rect
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 255, 255), -1)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 0), 2)
        cv2.putText(frame, note, (x + 25, h - 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    # Process hand landmarks if detected
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            index_finger_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            
            frame_height, frame_width, _ = frame.shape
            ix, iy = int(index_finger_tip.x * frame_width), int(index_finger_tip.y * frame_height)

            # Check if the index finger is inside any key
            for key_rect, note in keys:
                x, y, w, h = key_rect
                if x < ix < x + w and y < iy < y + h:
                    current_hovered_notes.append(note)
                    # Play sound only if it's a new note
                    if note not in last_played_notes:
                        piano_notes[note].play()
                    break
        
            # Highlight the keys being hovered over
            for key_rect, note in keys:
                 if note in current_hovered_notes:
                    x, y, w, h = key_rect
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), -1)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 0), 2)
                    cv2.putText(frame, note, (x + 25, h - 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

            # Draw hand landmarks on top of everything
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
    last_played_notes = current_hovered_notes

    cv2.imshow('Virtual Piano', frame)

    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

# --- Cleanup ---
cap.release()
cv2.destroyAllWindows()