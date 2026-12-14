"""Draw the GEV illustration used on the Courses page. Run: python3 scripts/gev-figure.py"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from scipy.stats import genextreme
for f in ("Regular", "Bold", "Italic"):
    fm.fontManager.addfont(f"assets/fonts/pdf/Commissioner-{f}.ttf")
plt.rcParams.update({"font.family": "Commissioner", "font.size": 13, "mathtext.fontset": "stix",
                     "axes.spines.top": False, "axes.spines.right": False,
                     "text.color": "#0f2a43", "axes.labelcolor": "#0f2a43", "axes.edgecolor": "#0f2a43"})
mu, sigma, xi = 0.0, 1.0, 0.15
g = genextreme(c=-xi, loc=mu, scale=sigma)        # SciPy's shape is c = -xi
q = g.ppf(0.9)                                    # 10-year return level
z = np.linspace(-2.4, 7.5, 800)
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=160)
ax.fill_between(z, g.pdf(z), where=z <= q, color="#c9dbe6", lw=0)
ax.fill_between(z, g.pdf(z), where=z >= q, color="#e0a184", lw=0)
ax.plot(z, g.pdf(z), color="#0f2a43", lw=3)
ax.plot([q, q], [0, g.pdf(q)], color="#a8431f", lw=2)
ax.annotate("10-year return level", (q, g.pdf(q)), (q + .45, .155), color="#a8431f", weight="bold",
            arrowprops=dict(arrowstyle="-", color="#a8431f", lw=1.4))
ax.annotate("Upper tail: 10% of annual maxima", (q + .75, .022), (q + 1.15, .095),
            arrowprops=dict(arrowstyle="-", color="#0f2a43", lw=1.2))
ax.text(7.5, .375, "Generalized extreme value distribution", ha="right", weight="bold", fontsize=15)
ax.text(7.5, .31, r"$G(z)=\exp\left\{-\left[1+\xi\left(\frac{z-\mu}{\sigma}\right)\right]^{-1/\xi}\right\}$",
        ha="right", fontsize=23)
ax.text(7.5, .262, r"$1+\xi(z-\mu)/\sigma>0,\ \ \sigma>0,\ \ \xi\neq 0$", ha="right", fontsize=15)
ax.set(xlim=(-2.4, 7.6), ylim=(0, .41), xticks=[], yticks=[], xlabel="Annual maximum, z", ylabel="Probability density")
fig.tight_layout()
fig.savefig("images/gev-distribution.png")
from PIL import Image
Image.open("images/gev-distribution.png").convert("RGB").save("assets/extreme-values.webp", quality=90)
