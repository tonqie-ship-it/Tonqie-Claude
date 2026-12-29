#!/usr/bin/env python3
"""Face points for tools/undereye.py. Needs `pip install mediapipe`, apt libegl1 libgles2, and face_landmarker.task from storage.googleapis.com/mediapipe-models.
Usage: python3 -I tools/landmarks.py <1080p copy.mp4> <face_landmarker.task> <out.npy>"""
import sys
import cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
f, task, out = sys.argv[1:4]
d = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=task), num_faces=1, min_face_detection_confidence=0.3, min_face_presence_confidence=0.3))
c = cv2.VideoCapture(f); P = []
while True:
    ok, a = c.read()
    if not ok: break
    r = d.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)[:1080])))  # upper part only, the face is larger there
    P.append([(q.x * 1080, q.y * 1080) for q in r.face_landmarks[0]] if r.face_landmarks else [(np.nan, np.nan)] * 478)
np.save(out, np.array(P, np.float32))
