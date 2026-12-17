"""Style one Matplotlib axis using an installed font that covers the given labels.

Axis styling adapted from SNL-UCSB/data-visualization-skill (MIT).
See LICENSE-upstream.txt beside this file.
"""
from functools import lru_cache

from matplotlib import font_manager
from matplotlib.ft2font import FT2Font


def style_axis(ax, labels):
    """Call after adding labels and a legend, before exporting the figure."""
    from matplotlib.text import Text

    texts = ax.findobj(Text)
    chars = {ord(c) for s in [*labels, *(t.get_text() for t in texts)] for c in s if not c.isspace()}
    preferred = ("Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans CJK KR", "NanumGothic")
    manager = font_manager.fontManager

    @lru_cache(maxsize=None)
    def covers_labels(filename):
        try:
            return chars.issubset(FT2Font(filename).get_charmap())
        except (OSError, RuntimeError):
            return False

    @lru_cache(maxsize=None)
    def choose_face(style, weight, variant, stretch):
        def rank(face):
            family = preferred.index(face.name) if face.name in preferred else len(preferred)
            distance = (manager.score_style(style, face.style) + manager.score_weight(weight, face.weight)
                        + manager.score_variant(variant, face.variant) + manager.score_stretch(stretch, face.stretch))
            return family, distance, face.name, face.fname

        for face in sorted(manager.ttflist, key=rank):
            if covers_labels(face.fname):
                return face
        raise ValueError("No installed Matplotlib font covers all requested labels")

    for text in texts:
        props = text.get_fontproperties().copy()
        face = choose_face(props.get_style(), props.get_weight(), props.get_variant(), props.get_stretch())
        props.set_family(face.name)  # Editable SVG text uses the family name.
        props.set_file(face.fname)   # Raster and embedded fonts use the checked file.
        text.set_fontproperties(props)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="out", length=3, width=0.5)
    return ax
