import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as PlotPath
from scipy.spatial.distance import pdist, squareform

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pgf_export import configure_pgf, save_pgf

# Generate Swiss Roll data
def generate_swiss_roll_2d(n_samples=80, noise=0.1):
    t = 1.5 * np.pi * (1 + 2 * np.random.rand(n_samples))
    x = t * np.cos(t)
    z = t * np.sin(t)

    # Add some noise
    x += noise * np.random.randn(n_samples)
    z += noise * np.random.randn(n_samples)

    return x, z, t

# Compute diffusion matrix (transition probabilities)
def compute_diffusion_matrix(x, z, t, sigma=1.0):
    # Order points by manifold parameter t for better matrix visualization
    sorted_indices = np.argsort(t)
    x_sorted = x[sorted_indices]
    z_sorted = z[sorted_indices]
    t_sorted = t[sorted_indices]

    # Compute pairwise distances in ambient space
    points = np.column_stack([x_sorted, z_sorted])
    distances = squareform(pdist(points))

    # Compute manifold distances (along parameter t)
    t_distances = np.abs(t_sorted[:, None] - t_sorted[None, :])

    # Combine spatial and manifold distances (emphasize manifold structure)
    combined_distances = distances + 0.5 * t_distances

    # Gaussian kernel for transition probabilities
    P = np.exp(-combined_distances**2 / (2 * sigma**2))

    # Make matrix sparser by thresholding small values
    P[P < 0.01] = 0

    # Normalize rows to make it a proper transition matrix
    row_sums = P.sum(axis=1)
    row_sums[row_sums == 0] = 1  # Avoid division by zero
    P = P / row_sums[:, None]

    return P, sorted_indices


def segment_path(segments):
    """Combine line segments into one PGF path without connecting their ends."""
    codes = np.tile([PlotPath.MOVETO, PlotPath.LINETO], len(segments))
    return PlotPath(segments.reshape(-1, 2), codes)


def draw_matrix(ax, matrix):
    """Use one butt-ended stroke per colored cell to keep all 500 rows in TeX."""
    rows, cols = matrix.shape
    ax.set(xlim=(0, cols), ylim=(rows, 0), aspect='equal')
    ax.axis('off')
    ax.apply_aspect()
    cell_height_pt = ax.get_window_extent().height * 72 / ax.figure.dpi / rows

    cmap = plt.get_cmap('Reds')
    ax.add_patch(Rectangle((0, 0), cols, rows, color=cmap(0), linewidth=0))
    colors = np.minimum((matrix / matrix.max() * cmap.N).astype(int), cmap.N - 1)
    for level in np.unique(colors):
        if level == 0:
            continue
        y, x = np.nonzero(colors == level)
        starts = np.column_stack((x, y + 0.5))
        segments = np.stack((starts, starts + [1, 0]), axis=1)
        # Batch matching colors but bound the length of each individual TeX path.
        for start in range(0, len(segments), 256):
            path = segment_path(segments[start:start + 256])
            ax.add_patch(PathPatch(path, facecolor='none', edgecolor=cmap(level),
                                   linewidth=cell_height_pt, capstyle='butt'))


if __name__ == '__main__':
    configure_pgf()
    # Create two subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    fig.subplots_adjust(left=0, right=1, top=1, bottom=0, wspace=0.02)
    np.random.seed(42)
    # Generate swiss roll point cloud (smaller for visualization clarity)
    x, z, t = generate_swiss_roll_2d(n_samples=500, noise=0.5)

    # Compute diffusion matrix
    P, sorted_indices = compute_diffusion_matrix(x, z, t, sigma=2)

    # Left plot: Diffusion Matrix
    draw_matrix(ax1, P)

    # Right plot: Swiss Roll with probability-weighted connections
    # Draw each undirected edge once, using the stronger transition.
    weights = np.maximum(P, P.T)
    i, j = np.nonzero(np.triu(weights > 0.02, k=1))
    points = np.column_stack((x, z))[sorted_indices]
    segments = np.stack((points[i], points[j]), axis=1)

    # Reuse PGF graphics states by grouping edges to 0.001 opacity precision.
    opacity = np.minimum(1, 2 * weights[i, j]).round(3)
    for alpha in np.unique(opacity):
        path = segment_path(segments[opacity == alpha])
        ax2.add_patch(PathPatch(path, facecolor='none', edgecolor='black',
                                linewidth=2, alpha=alpha, zorder=1))

    # Plot the swiss roll points on top
    ax2.scatter(x, z, c=t, cmap='viridis', s=100,
                alpha=0.5, edgecolors='white', linewidth=1, zorder=2)

    # Styling for swiss roll plot
    ax2.set_aspect('equal')
    ax2.axis('off')
    ax2.set_facecolor('white')

    # Clean overall styling
    fig.patch.set_facecolor('white')

    save_pgf(fig, 'figures/diffusion_swiss_roll.pgf', bbox_inches='tight',
                facecolor='white', edgecolor='none', pad_inches=1)
