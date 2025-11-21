# from .upfirdn2d import upfirdn2d  # Requires CUDA toolkit for compilation
from .upfirdn2d_native import upfirdn2d  # Pure PyTorch implementation (works on GPU without compilation)