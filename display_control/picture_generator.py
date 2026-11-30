import sys
import os
from pathlib import Path

# Adds the project_root to sys.path so it can access other directories for imports.
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# Assigns reqdir the required_files directory no matter the exact location path.
fontdir = os.path.join(str(project_root), "required_files", "font")

from PIL import Image, ImageDraw, ImageFont
from api_calling import requester

received_data = requester.get_departures("Vozovna Střešovice", 5)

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

black_image.save("black_picture.jpg", "JPEG")

# Making the draw object for the red image.
draw_red = ImageDraw.Draw(red_image)

draw_red.text(
    xy = (50, 120),
    text = received_data[1].get("line") + " | " + received_data[1].get("destination") + " | " + received_data[1].get("departure_time") + " | " + received_data[1].get("delay"),
    font = font,
    fill = 0
)

red_image.save("red_picture.jpg", "JPEG") # Saving the red image