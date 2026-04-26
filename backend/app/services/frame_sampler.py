"""Sample frames from uploaded video files or live streams."""
import io
import logging
from collections.abc import Iterator

import cv2
import numpy as np

logger = logging.getLogger(__name__)


def sample_frames_from_video(
    video_path: str, interval_sec: float = 3.0, max_frames: int = 100
) -> Iterator[tuple[float, bytes]]:
    """Yield (timestamp_sec, jpeg_bytes) sampled at the given interval."""
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    frame_step = int(fps * interval_sec)
    frame_idx = 0
    sampled = 0

    try:
        while sampled < max_frames:
            ret, frame = cap.read()
            if not ret:
                break

            if frame_idx % frame_step == 0:
                timestamp = frame_idx / fps
                ok, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
                if ok:
                    yield timestamp, buffer.tobytes()
                    sampled += 1

            frame_idx += 1
    finally:
        cap.release()


def bytes_to_frame(image_bytes: bytes) -> np.ndarray:
    arr = np.frombuffer(image_bytes, dtype=np.uint8)
    return cv2.imdecode(arr, cv2.IMREAD_COLOR)


def frame_to_jpeg(frame: np.ndarray, quality: int = 85) -> bytes:
    ok, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, quality])
    if not ok:
        raise RuntimeError("JPEG encoding failed")
    return buffer.tobytes()
