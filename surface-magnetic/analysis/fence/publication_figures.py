"""Three simple concept figures for the short blog post, using existing artwork.

The local field is the same calculated field as figure 09. The sphere is a
schematic of boundary confinement, not a solved spherical coil topology.
"""
import numpy as np
from run_figures import BG, INK, TEAL, RED, OUT, draw_field, save as save_figure
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.spatial import ConvexHull


def save(fig, name):
    save_figure(fig, name)
    svg = OUT / (name + '.svg')
    svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines()) + '\n')


def field_lines():
    fig, ax = plt.subplots(figsize=(11, 5.225))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    draw_field(ax)
    # Keep only the original field panel: no axes, annotation, title, or graph.
    ax.set_axis_off()
    save(fig, '12-picket-fence-concept')


def overall_arrangement():
    fig, ax = plt.subplots(figsize=(11, 6))
    fig.subplots_adjust(left=.025, right=.975, bottom=.035, top=.965)
    ax.set(xlim=(-3.25, 4.5), ylim=(-2.35, 2.35), aspect='equal')
    ax.set_axis_off()
    center = (-.9, 0)
    ax.add_patch(Circle(center, 1.91, facecolor='#ffe1ad', edgecolor='none'))
    ax.add_patch(Circle(center, 1.99, fill=False, edgecolor='#badbd9', lw=11))
    for i, theta in enumerate(np.linspace(0, 2*np.pi, 32, endpoint=False)):
        point = (center[0]+2.08*np.cos(theta), 2.08*np.sin(theta))
        ax.add_patch(Circle(point, .078, facecolor=TEAL if i % 2 else INK,
                            edgecolor=BG, lw=1.2, zorder=3))
    ax.text(*center, 'Hydrogen plasma', ha='center', va='bottom',
            fontsize=22, weight='bold')
    ax.text(center[0], -.35, 'Nearly field-free interior',
            ha='center', fontsize=13)
    ax.annotate('Many small magnetic elements', xy=(.571, 1.471),
                xytext=(1.65, 1.65), fontsize=14, va='center',
                arrowprops={'arrowstyle':'-', 'color':INK, 'lw':1.4})
    ax.annotate('Strong field\nnear the surface', xy=(1.07, -.25),
                xytext=(1.65, -.48), fontsize=14, va='center',
                arrowprops={'arrowstyle':'-', 'color':TEAL, 'lw':1.4})
    save(fig, '13-magnetic-sphere-concept')


def coil_arrangements():
    """Compare wire layouts; the local-coil polarities are deliberately unset."""
    view = np.array([3., -5., 3.])
    view /= np.linalg.norm(view)
    right = np.cross([0, 0, 1.], view)
    right /= np.linalg.norm(right)
    up = np.cross(view, right)
    t = np.linspace(0, 2*np.pi, 301)
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    fig.subplots_adjust(left=.02, right=.98, top=.87, bottom=.16, wspace=.08)
    for ax in axes:
        ax.set(xlim=(-1.13, 1.13), ylim=(-1.13, 1.13), aspect='equal')
        ax.axis('off')
        ax.add_patch(Circle((0, 0), 1, fc='#edf1ec', ec='#c4cecc', lw=1))

    def line(ax, xyz, color):
        x, y, depth = xyz @ right, xyz @ up, xyz @ view
        ax.plot(np.where(depth < 0, x, np.nan), np.where(depth < 0, y, np.nan),
                color=color, lw=1.2, alpha=.26, ls='--')
        ax.plot(np.where(depth >= 0, x, np.nan), np.where(depth >= 0, y, np.nan),
                color=color, lw=2.4)

    for i, theta in enumerate(np.linspace(.18, np.pi-.18, 12)):
        xyz = np.c_[np.sin(theta)*np.cos(t), np.sin(theta)*np.sin(t),
                    np.full_like(t, np.cos(theta))]
        line(axes[0], xyz, TEAL if i % 2 else RED)

    phi = (1+np.sqrt(5))/2
    vertices = np.array(
        [(0, a, b*phi) for a in (-1, 1) for b in (-1, 1)]
        + [(a, b*phi, 0) for a in (-1, 1) for b in (-1, 1)]
        + [(b*phi, 0, a) for a in (-1, 1) for b in (-1, 1)], float)
    vertices /= np.linalg.norm(vertices, axis=1)[:, None]
    centers = vertices[ConvexHull(vertices).simplices].mean(axis=1)
    centers /= np.linalg.norm(centers, axis=1)[:, None]
    directions = np.r_[vertices, centers]
    for normal in sorted(directions, key=lambda p: p @ view):
        u = np.cross(normal, [0, 0, 1.])
        if np.linalg.norm(u) < 1e-8:
            u = np.cross(normal, [0, 1., 0])
        u /= np.linalg.norm(u)
        w = np.cross(normal, u)
        xyz = normal[None, :] + .205*(np.cos(t)[:, None]*u + np.sin(t)[:, None]*w)
        line(axes[1], xyz, TEAL)

    axes[0].set_title('Latitude rings', fontsize=20, pad=14, weight='bold')
    axes[1].set_title('Separate surface coils', fontsize=20, pad=14, weight='bold')
    fig.text(.25, .10, 'Each wire goes around the sphere.\nNeighboring rings carry opposite currents.',
             ha='center', fontsize=12)
    fig.text(.75, .10, 'Each wire closes around a local patch.\nCoil axes point toward the center.',
             ha='center', fontsize=12)
    fig.text(.5, .025, 'Wire geometry only; field lines and electrical feeds are not shown. '
             'Surface-coil polarities are not specified here.', ha='center', fontsize=10, color='#526974')
    save(fig, '14-spherical-coil-arrangements')


if __name__ == '__main__':
    field_lines()
    overall_arrangement()
    coil_arrangements()
    print('Wrote concept figures 12–14 as SVG and PNG.')
