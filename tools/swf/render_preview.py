import sys
from PIL import Image
from swf_bitmap import get_bitmaps

# grid: sprite id -> (col,row); px positions from PlaceObject2 matrices (stage twips/20)
SLOTS = {
    500: (0, 0), 501: (2, 0),
    502: (0, 1), 503: (1, 1), 504: (2, 1),
    505: (0, 2), 506: (1, 2), 507: (2, 2),
    508: (0, 3), 509: (1, 3), 510: (2, 3),
}
SPRITE_TO_BMP = {
    500: (100, 101), 501: (102, 103),
    502: (104, 105), 503: (106, 107), 504: (108, 109),
    505: (110, 111), 506: (112, 113), 507: (114, 115),
    508: (116, 117), 509: (118, 119), 510: (120, 121),
}
COL_X = [46, 89, 132]
ROW_Y = [88, 125, 162, 199]
SCALE = 1.2
HIGHLIGHT_ID = 90
HL_POS = (55, 88)  # from PlaceObject2 depth5 charid92->91 tx=1100,ty=1760 /20

def render(swf_path, out_path, focus_sprite=None):
    bmps = get_bitmaps(swf_path)
    bg = bmps[1].convert('RGBA')
    canvas = bg.copy()
    for sid, (col, row) in SLOTS.items():
        pale_id, sel_id = SPRITE_TO_BMP[sid]
        use_id = sel_id if sid == focus_sprite else pale_id
        icon = bmps[use_id]
        cx = COL_X[col]
        cy = ROW_Y[row]
        iw, ih = icon.size
        scaled = icon.resize((round(iw*SCALE), round(ih*SCALE)), Image.NEAREST)
        sw, sh = scaled.size
        px = cx - sw//2
        py = cy - sh//2
        if sid == focus_sprite and HIGHLIGHT_ID in bmps:
            hl = bmps[HIGHLIGHT_ID]
            hx = cx - hl.width//2
            hy = cy - hl.height//2
            canvas.alpha_composite(hl, (hx, hy))
        canvas.alpha_composite(scaled, (px, py))
    canvas.save(out_path)
    print('saved', out_path)

if __name__ == '__main__':
    swf = sys.argv[1]
    outbase = sys.argv[2]
    render(swf, outbase + '_dinlenme.png', focus_sprite=None)
    render(swf, outbase + '_odak_violin.png', focus_sprite=500)
    render(swf, outbase + '_odak_mummy.png', focus_sprite=508)
