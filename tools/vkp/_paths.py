"""Paths shared by the VKP tools."""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MAINRAW = os.environ.get('W810_MAIN_RAW') or os.path.join(
    ROOT, 'firmware', 'W810_R4EA031_MAIN_GENERIC_HN_RED49.raw')
OUT = os.path.join(ROOT, 'build', 'vkp')
os.makedirs(OUT, exist_ok=True)
