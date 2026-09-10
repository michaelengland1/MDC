import argparse
import json
import os

parser = argparse.ArgumentParser(description="Generate Power BI light/dark theme JSON files from a products config.")
parser.add_argument(
    "--config",
    default=os.path.join(os.path.dirname(__file__), "..", "config", "products.template.json"),
    help="Path to a products config JSON (base template or a prospect copy under config/prospects/).",
)
parser.add_argument(
    "--name",
    default="E-Commerce_One_Page",
    help="Base name used for the generated theme files, e.g. <name>.light.json.",
)
parser.add_argument(
    "--output-dir",
    default=os.path.join(os.path.dirname(__file__), "..", "theme"),
    help="Directory to write the generated theme files.",
)
args = parser.parse_args()

with open(args.config, encoding="utf-8") as f:
    config = json.load(f)

colors = config["colors"]
brand_name = config.get("brand_name", args.name)


def build_theme(mode):
    mode_colors = colors[mode]
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/themes/v1.0.0/schema.json",
        "name": f"{brand_name} {mode.capitalize()}",
        "background": mode_colors["background"],
        "foreground": mode_colors["foreground"],
        "tableAccent": colors["dataColors"][0],
        "dataColors": colors["dataColors"],
        "good": colors["good"],
        "neutral": colors["neutral"],
        "bad": colors["bad"],
        "visualStyles": {
            "*": {
                "*": {
                    "title": [
                        {
                            "fontFamily": "Aptos Semibold",
                            "color": {"solid": {"color": mode_colors["foreground"]}},
                            "fontSize": 11,
                        }
                    ],
                    "labels": [
                        {
                            "fontFamily": "Aptos",
                            "color": {"solid": {"color": mode_colors["foreground"]}},
                        }
                    ],
                    "background": [
                        {
                            "color": {"solid": {"color": mode_colors["cardBackground"]}},
                            "transparency": 0,
                        }
                    ],
                }
            }
        },
    }


os.makedirs(args.output_dir, exist_ok=True)
for mode in ("light", "dark"):
    theme = build_theme(mode)
    output_path = os.path.join(args.output_dir, f"{args.name}.{mode}.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(theme, f, indent=2)
    print(f"Generated {output_path}")
