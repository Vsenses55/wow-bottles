"""Build the flow map the Liquid oil reveal uses.

Each pixel of the output stores when the oil should reach it (black = first,
white = last), measured along the splash shape from a source point.

Usage:
    pip install numpy pillow scipy scikit-image
    python tools/make_flowmap.py path/to/Splash.png SRC_X SRC_Y assets/v9/flow.png

SRC_X / SRC_Y: where the oil starts, in the splash image's own pixels
(for the avocado splash this is 692 600, the dip under the avocado).
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
from skimage.graph import MCP_Geometric

splash_path, sx, sy, out_path = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
A = np.array(Image.open(splash_path).convert('RGBA'))[..., 3].astype(float)
S = 2                                   # work at half resolution
a = A[::S, ::S]
M = nd.binary_dilation(a > 12, iterations=2)
lab, _ = nd.label(M)
src = (sy // S, sx // S)
if not lab[src]:
    raise SystemExit('Source point is not on the splash; pick a point inside the liquid.')
main = lab == lab[src]
dist, _ = MCP_Geometric(np.where(main, 1.0, np.inf)).find_costs([src])
dist[~main] = np.nan
dmax = np.nanmax(dist)
# loose spray drops: arrive just after the nearest part of the ribbon
edt, idx = nd.distance_transform_edt(~main, return_indices=True)
t = np.where(main, dist, dist[idx[0], idx[1]] + edt * 1.3)
t = np.clip(np.where(M, t, np.nan) / dmax, 0, 1.25) / 1.25
t = np.where(np.isnan(t), 1.0, t)
Image.fromarray((t * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)).save(out_path)
print('wrote', out_path, f'({t.shape[1]}x{t.shape[0]})')
