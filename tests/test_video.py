import cv2


def test_sample_video_is_readable(sample_video):
    assert sample_video.exists()
    assert sample_video.stat().st_size > 0

    cap = cv2.VideoCapture(str(sample_video))
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.release()

    assert frame_count == 10