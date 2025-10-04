import cv2
import numpy as np
from scipy.signal import savgol_filter
import matplotlib
matplotlib.use('Agg')  # Используем бэкенд без GUI
import matplotlib.pyplot as plt
import os

def compress_video(input_path, output_path, bitrate):
    print(f"Compressing {input_path} to {output_path} with bitrate {bitrate}")
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        print(f"Cannot open video: {input_path}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        out.write(frame)
        frame_count += 1

    cap.release()
    out.release()
    print(f"Compressed video saved: {output_path}, frames: {frame_count}")


def compute_diff_video(original_path, compressed_path, output_path, contrast):
    print(f"Computing diff between {original_path} and {compressed_path}")
    cap1 = cv2.VideoCapture(original_path)
    cap2 = cv2.VideoCapture(compressed_path)

    if not cap1.isOpened():
        print(f"Cannot open original video: {original_path}")
        return [], 0
    if not cap2.isOpened():
        print(f"Cannot open compressed video: {compressed_path}")
        return [], 0

    fps = cap1.get(cv2.CAP_PROP_FPS)
    width = int(cap1.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap1.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    diffs = []
    frame_idx = 0
    while True:
        ret1, frame1 = cap1.read()
        ret2, frame2 = cap2.read()
        if not (ret1 and ret2):
            break

        diff