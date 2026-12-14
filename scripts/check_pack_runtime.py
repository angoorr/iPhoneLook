"""Identify dependency failures before browser CI."""
from importlib import import_module
from importlib.metadata import packages_distributions

from packaging.utils import canonicalize_name

owners = packages_distributions().get("cv2", [])
if [canonicalize_name(name) for name in owners] != ["opencv-python"]:
    raise SystemExit(f"Expected one desktop OpenCV provider for cv2, found {owners!r}.")
for name in ("cv2", "numpy", "gguf", "omegaconf", "diffusers", "peft", "rotary_embedding_torch"):
    print(f"Checking import {name}", flush=True)
    import_module(name)

import cv2
import numpy

image = numpy.zeros((3, 3), dtype=numpy.uint8)
image[1, 1] = 1
result = cv2.dilate(image, numpy.ones((3, 3), dtype=numpy.uint8))
if result.shape != image.shape or not numpy.all(result == 1):
    raise SystemExit(f"OpenCV dilation returned unexpected pixels: {result.tolist()!r}.")
print(f"Verified OpenCV dilation with {owners[0]}.", flush=True)
