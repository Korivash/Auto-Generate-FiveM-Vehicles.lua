import argparse
import html
import pathlib
import re
import sys

CATEGORY_MAP = {
    "VC_COMPACT": "compacts",
    "VC_SEDAN": "sedans",
    "VC_SUV": "suvs",
    "VC_COUPE": "coupes",
    "VC_MUSCLE": "muscle",
    "VC_SPORT_CLASSIC": "sportsclassics",
    "VC_SPORT": "sports",
    "VC_SUPER": "super",
    "VC_MOTORCYCLE": "motorcycles",
    "VC_OFF_ROAD": "offroad",
    "VC_INDUSTRIAL": "industrial",
    "VC_UTILITY": "utility",
    "VC_VAN": "vans",
    "VC_CYCLE": "cycles",
    "VC_BOAT": "boats",
    "VC_HELICOPTER": "helicopters",
    "VC_PLANE": "planes",
    "VC_SERVICE": "service",
    "VC_EMERGENCY": "emergency",
    "VC_MILITARY": "military",
    "VC_COMMERCIAL": "commercial",
    "VC_OPEN_WHEEL": "openwheel",
}

TYPE_BY_CATEGORY = {
    "motorcycles": "bike",
    "cycles": "bike",
    "boats": "boat",
    "helicopters": "heli",
    "planes": "plane",
}

DEFAULT_CATEGORY = "super"


def tag(block, name):
    match = re.search(rf"<{name}>\s*(.*?)\s*</{name}>", block, re.IGNORECASE | re.DOTALL)
    return html.unescape(match.group(1)) if match else ""


def read_meta(text, price, shop):
    # Many shared cars ship broken XML, so this looks for tags instead of using an XML parser.
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    vehicles = []
    for block in re.split(r"(?=<modelName>)", text, flags=re.IGNORECASE)[1:]:
        model = tag(block, "modelName").lower()
        if not model:
            continue
        category = CATEGORY_MAP.get(tag(block, "vehicleClass").upper(), DEFAULT_CATEGORY)
        make = tag(block, "vehicleMakeName")
        vehicles.append({
            "model": model,
            "name": model.capitalize(),
            "brand": make.capitalize() if make else "Unknown",
            "price": price,
            "category": category,
            "type": TYPE_BY_CATEGORY.get(category, "automobile"),
            "shop": shop,
        })
    return vehicles


def scan(folder, price, shop):
    found = {}
    for path in sorted(folder.rglob("*vehicles.meta")):
        try:
            text = path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError as error:
            print(f"Skipped {path}: {error}")
            continue
        for vehicle in read_meta(text, price, shop):
            if vehicle["model"] in found:
                print(f"Skipped a second '{vehicle['model']}' in {path}")
                continue
            found[vehicle["model"]] = vehicle
    return list(found.values())


def lua_value(value):
    if isinstance(value, int):
        return str(value)
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'").replace("\n", " ") + "'"


def to_lua(vehicles):
    lines = ["local Vehicles = {"]
    for vehicle in sorted(vehicles, key=lambda v: (v["category"], v["model"])):
        lines.append("    { " + ", ".join(f"{key} = {lua_value(value)}" for key, value in vehicle.items()) + " },")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Make a QBCore vehicle list from the vehicles.meta files of a FiveM server.")
    parser.add_argument("folder", type=pathlib.Path, help="your vehicles folder, for example C:/FXServer/resources/[vehicles]")
    parser.add_argument("-o", "--output", type=pathlib.Path, default=pathlib.Path("vehicles.lua"))
    parser.add_argument("--price", type=int, default=20000, help="price for every vehicle (default: 20000)")
    parser.add_argument("--shop", default="pdm", help="shop for every vehicle (default: pdm)")
    args = parser.parse_args()

    if not args.folder.is_dir():
        print(f"Folder not found: {args.folder}")
        return 1
    vehicles = scan(args.folder, args.price, args.shop)
    if not vehicles:
        print(f"No vehicles.meta files with vehicles found in {args.folder}")
        return 1
    args.output.write_text(to_lua(vehicles), encoding="utf-8")
    print(f"{len(vehicles)} vehicles written to {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
