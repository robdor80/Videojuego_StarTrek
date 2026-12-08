"""Compare the frontal scene depths of cloth and skin in configurable pixel regions."""
from array import array
import json
from pathlib import Path
import statistics
import sys


def load_depth(path, width, height):
    values = array("f")
    values.frombytes(path.read_bytes())
    if len(values) != width * height:
        raise ValueError(f"{path}: expected {width * height} float32 samples")
    return values


def compare(cloth, skin, boxes, width):
    gaps = []
    exposed_ahead = 0
    uncovered = 0
    for x0,y0,x1,y1 in boxes:
        for y in range(y0,y1):
            for x in range(x0,x1):
                index = y * width + x
                if skin[index] >= 10000:
                    continue
                if cloth[index] >= 10000:
                    uncovered += 1
                    continue
                gap = (skin[index] - cloth[index]) * 10
                gaps.append(gap)
                exposed_ahead += gap < -.1
    return {"shared_screen_samples":len(gaps),"skin_in_front_samples":exposed_ahead,
            "skin_without_cloth_along_ray":uncovered,
            "median_clearance_along_view_mm":round(statistics.median(gaps),3) if gaps else None}


def main(input_dir, output, config):
    run = json.loads((input_dir/"visual_final.json").read_text(encoding="utf-8"))
    width,height = config.get("size", [750,850])
    regions = config["regions"]
    result = {}
    for name,row in run["profiles"].items():
        if "render_depth" not in row:
            continue
        data = {part:load_depth(input_dir/path,width,height) for part,path in row["render_depth"].items()}
        cloth, = set(data) - {"Face","Body"}
        result[name] = {area:compare(data[cloth],data[region["component"]],region["boxes"],width)
                        for area,region in regions.items()}
    output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    folder,output,settings = map(Path, sys.argv[1:])
    main(folder,output,json.loads(settings.read_text(encoding="utf-8-sig")))
