"""Draw the two measured defect fractions at each size. No trend line is fitted."""
import csv
import math
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 750, 245
LEFT, RIGHT, TOP, BOTTOM = 60, 728, 53, 187


def add(parent, tag, text=None, **attrs):
    node = ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})
    if text is not None:
        node.text = str(text)
    return node


def marker(svg, x, y, seed):
    if seed == 0:
        add(svg, "circle", cx=x, cy=y, r=5.5, fill="#17655f", stroke="#ffffff", stroke_width=1)
    else:
        points = " ".join(f"{x+dx:.2f},{y+dy:.2f}" for dx,dy in ((0,-6.5),(6.5,0),(0,6.5),(-6.5,0)))
        add(svg, "polygon", points=points, fill="#ab4826", stroke="#ffffff", stroke_width=1)


def main():
    with (ROOT/"results.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    sizes = sorted({int(r["n"]) for r in rows})
    by_size = {(int(r["n"]),int(r["seed"])): 100*float(r["nonhex_fraction"]) for r in rows}
    ymax = max(10, 2*math.ceil(max(by_size.values())/2))
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(WIDTH), height=str(HEIGHT),
                     viewBox=f"0 0 {WIDTH} {HEIGHT}")
    add(svg,"title",text="Nonhexagonal Voronoi cell fractions for two local logarithmic energy relaxations")
    add(svg,"rect",x=0,y=0,width=WIDTH,height=HEIGHT,fill="#ffffff")
    plot = add(svg,"g",font_family="Arial, sans-serif",font_size=14,fill="#263b43")
    add(plot,"text",text="Nonhexagonal cells (%)",x=LEFT,y=28,font_weight="bold",font_size=16)
    for x0, seed, label in [(335,0,"Fibonacci start"),(520,47,"Perturbed start (47)")]:
        marker(plot,x0,24,seed)
        add(plot,"text",text=label,x=x0+13,y=29)
    yval = lambda y: BOTTOM-(BOTTOM-TOP)*y/ymax
    for y in range(0,ymax+1,2):
        yy=yval(y)
        add(plot,"line",x1=LEFT,y1=yy,x2=RIGHT,y2=yy,stroke="#d5dedd",stroke_width=1)
        add(plot,"text",text=y,x=LEFT-12,y=yy+4,text_anchor="end")
    lo,hi = math.log(sizes[0]),math.log(sizes[-1])
    for n in sizes:
        x = LEFT+22+(RIGHT-LEFT-44)*(math.log(n)-lo)/(hi-lo)
        values = [(x-5, yval(by_size[(n,0)]),0), (x+5,yval(by_size[(n,47)]),47)]
        add(plot,"line",x1=values[0][0],y1=values[0][1],x2=values[1][0],y2=values[1][1],
            stroke="#9ba6a4",stroke_width=1.2)
        for xx, yy, seed in values:
            marker(plot,xx,yy,seed)
        add(plot,"text",text=n,x=x,y=BOTTOM+23,text_anchor="middle")
    add(plot,"text",text="Sites on the unit sphere (log scale)",x=(LEFT+RIGHT)/2,y=238,text_anchor="middle")
    ET.ElementTree(svg).write(ROOT/"defects.svg",encoding="utf-8",xml_declaration=True)


if __name__ == "__main__":
    main()
