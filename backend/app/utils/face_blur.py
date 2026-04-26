"""Privacy-preserving face blur using OpenCV Haar cascade.

Faces are blurred BEFORE frames are sent anywhere downstream. Guest privacy
is protected by default; raw frames are never persisted unless explicitly
configured otherwise.
"""
import cv2
import numpy as np

_cascade: cv2.CascadeClassifier | None = None


def _get_cascade() -> cv2.CascadeClassifier:
    global _cascade
    if _cascade is None:
        path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        _cascade = cv2.CascadeClassifier(path)
    return _cascade


def blur_faces(frame: np.ndarray, blur_strength: int = 51) -> np.ndarray:
    """Return a copy of frame with detected faces Gaussian blurred."""
    if blur_strength % 2 == 0:
        blur_strength += 1

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = _get_cascade().detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )

    out = frame.copy()
    for x, y, w, h in faces:
        roi = out[y : y + h, x : x + w]
        out[y : y + h, x : x + w] = cv2.GaussianBlur(
            roi, (blur_strength, blur_strength), 0
        )
    return out
