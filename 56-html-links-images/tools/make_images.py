"""Draws the two example pictures (a made-up face and a latte cup) so no real person's photo is used.
Usage: python3 tools/make_images.py   (writes example/profile/images/me.png and example/cafe-site/images/latte.png)"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 4  # draw big, then shrink for smooth edges


def face(path):
    w = h = 400 * S
    im = Image.new("RGB", (w, h), "#DCE8F7")
    d = ImageDraw.Draw(im)
    d.ellipse([60 * S, 300 * S, 340 * S, 560 * S], fill="#2459C9")            # shoulders
    d.rectangle([170 * S, 250 * S, 230 * S, 320 * S], fill="#F2C9A5")         # neck
    d.ellipse([95 * S, 70 * S, 305 * S, 300 * S], fill="#F5D2B3")             # head
    d.pieslice([85 * S, 50 * S, 315 * S, 250 * S], 180, 360, fill="#3B2A22")  # hair
    d.ellipse([150 * S, 165 * S, 170 * S, 185 * S], fill="#1D2330")           # eyes
    d.ellipse([230 * S, 165 * S, 250 * S, 185 * S], fill="#1D2330")
    d.arc([160 * S, 190 * S, 240 * S, 250 * S], 20, 160, fill="#A33131", width=7 * S)  # smile
    im.resize((400, 400), Image.LANCZOS).save(path)


def latte(path):
    w, h = 480 * S, 360 * S
    im = Image.new("RGB", (w, h), "#F4ECE1")
    d = ImageDraw.Draw(im)
    d.ellipse([60 * S, 250 * S, 420 * S, 320 * S], fill="#E2D3BF")             # saucer
    d.rounded_rectangle([120 * S, 110 * S, 360 * S, 290 * S], radius=60 * S, fill="#FFFFFF")  # cup
    d.ellipse([340 * S, 150 * S, 420 * S, 240 * S], outline="#FFFFFF", width=18 * S)        # handle
    d.ellipse([130 * S, 90 * S, 350 * S, 140 * S], fill="#B07A4A")             # coffee
    d.ellipse([200 * S, 100 * S, 280 * S, 130 * S], fill="#F3E3CF")            # milk heart-ish
    im.resize((480, 360), Image.LANCZOS).save(path)


face(os.path.join(HERE, "example/profile/images/me.png"))
latte(os.path.join(HERE, "example/cafe-site/images/latte.png"))
print("images done")
