import sys
import os
import json
from pathlib import Path

# Adds the project_root to sys.path so it can access other directories for imports.
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# Assigns reqdir the required_files directory no matter the exact location path.
fontdir = os.path.join(str(project_root), "required_files", "font")

from PIL import Image, ImageDraw, ImageFont
from api_calling import requester
from display_control import data_comparer

received_data = requester.get_departures("Vozovna Střešovice", 6)

# Checks if there is a difference between the new data and the current data, if not it shuts down the script
if data_comparer.compare_diff(received_data) == False:
    print("The data is the same. Exiting the script...")
    sys.exit()
else:
    print("The data is different. Continuing on...")

black_image = Image.new('1', (800, 480), 255)
red_image = Image.new('1', (800, 480), 255)

# Making the draw object for the black image.
draw_black = ImageDraw.Draw(black_image)

# text
font = ImageFont.truetype(os.path.join(fontdir, "Amble-Regular.ttf"), 18)

# Draws the desired text.
draw_black.text(
    xy = (50, 80),
    text = received_data[0].get("line") + " | " + received_data[0].get("destination") + " | " + received_data[0].get("departure_time") + " | " + received_data[0].get("delay"),
    font = font,
    fill = 0
    )

# Saves the black image into the existing file
black_image.save(project_root / "required_files" / "current_black.png", "PNG")

# Making the draw object for the red image.
draw_red = ImageDraw.Draw(red_image)

draw_red.text(
    xy = (50, 120),
    text = received_data[1].get("line") + " | " + received_data[1].get("destination") + " | " + received_data[1].get("departure_time") + " | " + received_data[1].get("delay"),
    font = font,
    fill = 0
)

# Saves the red image into the existing file
red_image.save(project_root / "required_files" / "current_red.png", "PNG")

# Save the current data into the json file
with open(project_root / "required_files" / "last_shown.json", "w", encoding="utf-8") as file:
    json.dump(received_data, file, indent=4, ensure_ascii=False)