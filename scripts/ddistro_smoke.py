"""Smoke test for ddistro_component: OmniVoice's imports load and PyTorch runs on CUDA.

It does not import server.py, which loads the model from Hugging Face when the service starts.
"""
import os
import sys

import fastapi  # noqa: F401
import librosa  # noqa: F401
import torch
import transformers  # noqa: F401
from omnivoice import OmniVoice, OmniVoiceGenerationConfig  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import language_profiles  # noqa: F401,E402
import voice_library  # noqa: F401,E402
import voice_management  # noqa: F401,E402

if not torch.cuda.is_available():
    raise SystemExit("PyTorch cannot use the GPU.")
print(f"CUDA works: {(torch.ones(4, device='cuda') * 2).sum().item():.0f} on {torch.cuda.get_device_name(0)}")
print(f"OmniVoice imports load (torch {torch.__version__}).")
