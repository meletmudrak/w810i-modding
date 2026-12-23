import struct, zlib, os, colorsys
from PIL import Image

ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ikonlar", "kaynak_54px")

CHAT_BUBBLE = "konusma_balonu.png"  # black dotted-border square keyed out, bubble-only silhouette (see konusma_balonu.png generation)
WARNING_BURST = "unlem.png"

# slot -> (bitmap id pale, bitmap id selected, pale-state src file, selected-state src file, label)
# normally pale/selected use the same source icon (just dimmed vs full color).
# "message" slot is special: two DIFFERENT icons -- chat bubble at rest,
# morphs into the red "!!!" burst only on hover.
ICON_MAP = [
    (100, 101, "keman.png", "keman.png", "violin"),
    (102, 103, CHAT_BUBBLE, WARNING_BURST, "message"),
    (104, 105, "yarasa.png", "yarasa.png", "bat"),
    (106, 107, "kitap.png", "kitap.png", "book"),
    (108, 109, "sarimsak.png", "sarimsak.png", "garlic"),
    (110, 111, "vampir_kadin.png", "vampir_kadin.png", "face"),
    (112, 113, "disler.png", "disler.png", "fangs"),
    (114, 115, "mumlar.png", "mumlar.png", "candles"),
    (116, 117, "mumya.png", "mumya.png", "mummy"),
    (118, 119, "kilic_kafatasi.png", "kilic_kafatasi.png", "sword_skull"),
    (120, 121, "hac.png", "hac.png", "cross_pendant"),
]

BMP_W, BMP_H = 32, 30

def fit_icon(src_path, w=BMP_W, h=BMP_H):
    im = Image.open(src_path).convert("RGBA")
    src_w, src_h = im.size
    scale = min(w / src_w, h / src_h)
    new_w = max(1, round(src_w * scale))
    new_h = max(1, round(src_h * scale))
    resized = im.resize((new_w, new_h), Image.LANCZOS)
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ox = (w - new_w) // 2
    oy = (h - new_h) // 2
    canvas.paste(resized, (ox, oy), resized)
    return canvas

def adjust(im, val_mult, sat_mult):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    out = Image.new("RGBA", (w, h))
    opx = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                opx[x, y] = (0, 0, 0, 0)
                continue
            hh, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            s = max(0.0, min(1.0, s * sat_mult))
            v = max(0.0, min(1.0, v * val_mult))
            nr, ng, nb = colorsys.hsv_to_rgb(hh, s, v)
            opx[x, y] = (round(nr * 255), round(ng * 255), round(nb * 255), a)
    return out

def encode_tag36_fmt5(char_id, im):
    w, h = im.size
    px = im.load()
    raw = bytearray()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            pr = r * a // 255
            pg = g * a // 255
            pb = b * a // 255
            raw += bytes([a, pr, pg, pb])
    comp = zlib.compress(bytes(raw), 9)
    payload = struct.pack("<HBHH", char_id, 5, w, h) + comp
    return payload

def build_all(preview_dir=None):
    payloads = {}
    for pale_id, sel_id, pale_fname, sel_fname, label in ICON_MAP:
        pale_base = fit_icon(os.path.join(ICON_DIR, pale_fname))
        sel_base = fit_icon(os.path.join(ICON_DIR, sel_fname))
        pale = adjust(pale_base, val_mult=0.80, sat_mult=0.82)
        selected = adjust(sel_base, val_mult=1.05, sat_mult=1.05)
        payloads[pale_id] = encode_tag36_fmt5(pale_id, pale)
        payloads[sel_id] = encode_tag36_fmt5(sel_id, selected)
        if preview_dir:
            os.makedirs(preview_dir, exist_ok=True)
            pale.save(os.path.join(preview_dir, f"{pale_id}_{label}_pale.png"))
            selected.save(os.path.join(preview_dir, f"{sel_id}_{label}_sel.png"))
    return payloads

if __name__ == "__main__":
    payloads = build_all(preview_dir="build/ikonlar")
    for cid, p in sorted(payloads.items()):
        print(cid, len(p))
