import cv2
import numpy as np
import pytest


def make_test_video(path, n_frames=10, width=64, height=48, fps=10.0):
    # uint8 pixels max out at 255, so the last frame's value (n_frames - 1) * 20 must fit
    if (n_frames - 1) * 20 > 255:
        raise ValueError(f"n_frames={n_frames} is too large; the maximum is 13")

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(path), fourcc, fps, (width, height))
    if not writer.isOpened():
        raise RuntimeError(f"Could not open video writer for {path}")

    for i in range(n_frames):
        pixel_value = i * 20
        frame = np.full((height, width, 3), pixel_value, dtype=np.uint8)
        writer.write(frame)

    writer.release()
    return path


@pytest.fixture
def sample_video(tmp_path):
    return make_test_video(tmp_path / "sample.mp4")