"""Draw the README images from the data in this repository.

    pip install -r scripts/requirements.txt
    python scripts/make_maps.py

Writes a light and a dark version of each image to docs/images/.
"""
from pathlib import Path

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch, Patch

ROOT = Path(__file__).resolve().parents[1]
BOUNDARIES = ROOT / "data" / "boundaries"
TABLES = ROOT / "data" / "tables"
OUT = ROOT / "docs" / "images"
AREA_CRS = 9680  # WGS 84 / TM 90 NE, metres

plt.rcParams["font.family"] = ["Carlito", "Calibri", "Liberation Sans", "DejaVu Sans"]

THEMES = {
    "light": dict(bg="#ffffff", ink="#191919", muted="#666666", land="#efefef", line="#c2c2c2",
                  accent="#257de0", accent2="#f47230", box="#e8f1fd", off="#f3f3f3",
                  ramp=["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]),
    "dark": dict(bg="#0d1117", ink="#efefef", muted="#9c9c9c", land="#262b33", line="#4a515c",
                 accent="#338ced", accent2="#e76624", box="#12294a", off="#1b2027",
                 ramp=["#0e3d7e", "#1b64be", "#338ced", "#84b9f3", "#cce3fd"]),
}


def load(name):
    return gpd.read_file(f"zip://{BOUNDARIES / f'{name}.zip'}").to_crs(AREA_CRS)


def panel(ax, title, subtitle, t):
    ax.set_axis_off()
    ax.set_aspect("equal")
    ax.text(0, 1.10, title, transform=ax.transAxes, fontsize=25, weight="bold", color=t["ink"])
    ax.text(0, 1.035, subtitle, transform=ax.transAxes, fontsize=17, color=t["muted"])


def save(fig, name, theme):
    fig.savefig(OUT / f"{name}-{theme}.png", dpi=110, facecolor=fig.get_facecolor())
    plt.close(fig)


def layers(d, theme):
    t = THEMES[theme]
    fig, axes = plt.subplots(1, 3, figsize=(16, 9.2), facecolor=t["bg"])
    fig.subplots_adjust(left=0.02, right=0.98, top=0.87, bottom=0.12, wspace=0.05)

    ax = axes[0]
    d["division"].plot(ax=ax, color=t["box"], edgecolor=t["accent"], linewidth=1.4)
    for _, r in d["division"].iterrows():
        p = r.geometry.representative_point()
        narrow = r.DIVISION_NAME == "Chattogram"
        ax.text(p.x - 4000 * narrow, p.y, r.DIVISION_NAME, ha="center", va="center", fontsize=11.5 if narrow else 14, color=t["ink"])
    panel(ax, "Divisions", "8 areas", t)

    ax = axes[1]
    d["district"].plot(ax=ax, color=t["box"], edgecolor=t["accent"], linewidth=0.8)
    panel(ax, "Districts", "64 areas", t)

    ax = axes[2]
    d["division"].plot(ax=ax, color=t["land"], edgecolor=t["line"], linewidth=0.8)
    d["municipality"].plot(ax=ax, color=t["accent"], linewidth=0)
    d["citycorporation"].plot(ax=ax, color=t["accent2"], linewidth=0)
    panel(ax, "Urban areas", "Municipalities and city corporations", t)
    ax.legend(handles=[Patch(color=t["accent"], label="328 municipalities"),
                       Patch(color=t["accent2"], label="12 city corporations")],
              loc="lower left", frameon=False, fontsize=15, labelcolor=t["ink"], bbox_to_anchor=(-0.03, -0.15))
    save(fig, "layers", theme)


def district_maps(d, theme):
    t = THEMES[theme]
    maps = [
        ("Population density", "People per km²", "density", [500, 1000, 1500, 2500], "{:,.0f}"),
        ("Literacy rate", "% of people aged 7 and over", "literacy", [68, 72, 76, 80], "{:.0f}%"),
        ("Internet use", "% of people aged 5 and over", "internet", [20, 25, 30, 40], "{:.0f}%"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(16, 9.2), facecolor=t["bg"])
    fig.subplots_adjust(left=0.02, right=0.98, top=0.87, bottom=0.12, wspace=0.05)
    for ax, (title, sub, col, cuts, fmt) in zip(axes, maps):
        cls = pd.cut(d["district"][col], [-float("inf"), *cuts, float("inf")], labels=False, right=False)
        d["district"].plot(ax=ax, color=[t["ramp"][i] for i in cls], edgecolor=t["bg"], linewidth=0.7)
        panel(ax, title, sub, t)
        f = [fmt.format(c) for c in cuts]
        names = [f"Under {f[0]}", *[f"{a} to {b}" for a, b in zip(f, f[1:])], f"{f[-1]} and over"]
        ax.legend(handles=[Patch(color=c, label=n) for c, n in zip(t["ramp"], names)], loc="lower left",
                  frameon=False, fontsize=14, labelcolor=t["ink"], bbox_to_anchor=(-0.03, -0.15))
    save(fig, "district-maps", theme)


def hierarchy(theme):
    """Shape diagram of how the census areas nest."""
    t = THEMES[theme]
    fig, ax = plt.subplots(figsize=(16, 5.2), facecolor=t["bg"])
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_xlim(0, 160)
    ax.set_ylim(0, 52)
    ax.set_axis_off()

    def box(x, y, w, title, note, on):
        ax.add_patch(FancyBboxPatch((x, y), w, 13, boxstyle="round,pad=0,rounding_size=2",
                                    fc=t["box"] if on else t["off"], ec=t["accent"] if on else t["line"], lw=2))
        ax.text(x + w / 2, y + 8.2, title, ha="center", va="center", fontsize=22, weight="bold", color=t["ink"])
        ax.text(x + w / 2, y + 3.8, note, ha="center", va="center", fontsize=16, color=t["muted"])

    def arrow(a, b):
        ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=t["muted"], lw=2, mutation_scale=20))

    top = [("Division", "8 areas", True), ("District", "64 areas", True), ("Upazila", "incomplete file", False),
           ("Union", "incomplete file", False)]
    for i, (a, b, on) in enumerate(top):
        box(4 + i * 40, 33, 32, a, b, on)
        if i:
            arrow((4 + i * 40 - 8, 39.5), (4 + i * 40, 39.5))
    low = [("Municipality", "328 areas", True), ("City corporation", "12 areas", True),
           ("Mauza and village", "incomplete files", False), ("Enumeration area", "incomplete file", False)]
    for i, (a, b, on) in enumerate(low):
        box(4 + i * 40, 7, 32, a, b, on)
    arrow((60, 33), (60, 20))
    arrow((54, 33), (30, 20))
    arrow((140, 33), (108, 20))
    arrow((116, 13.5), (124, 13.5))
    save(fig, "area-levels", theme)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    d = {n: load(n) for n in ("division", "district", "municipality", "citycorporation")}
    dist = d["district"]
    dist["density"] = dist["TOTAL_POP"] / (dist.area / 1e6)
    # Columns whose district rows were checked. See docs/data-notes.md for the ones to avoid.
    table = pd.read_excel(TABLES / "district_census_tables.xlsx", sheet_name="Merged_All_Table").set_index("District")
    dist["literacy"] = dist["DISTRICT_NAME"].map(table["Literacy Rate_7year+_Overall"])
    dist["internet"] = dist["DISTRICT_NAME"].map(table["%_Inernet_Total_5year+"])
    assert dist[["density", "literacy", "internet"]].notna().all().all()
    # Simplify for drawing only
    for g in d.values():
        g["geometry"] = g.simplify(150)
    for theme in THEMES:
        layers(d, theme)
        district_maps(d, theme)
        hierarchy(theme)


if __name__ == "__main__":
    main()
