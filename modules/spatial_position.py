
def get_position(x_center, frame_width):
    """
    Object ki horizontal position identify karta hai.
    Output: left, center, right
    """

    if frame_width <= 0:
        raise ValueError("Frame width must be greater than zero")

    if not 0 <= x_center <= frame_width:
        raise ValueError("Object center must be within the frame")

    if x_center < frame_width * 0.33:
        return "left"

    elif x_center > frame_width * 0.66:
        return "right"

    else:
        return "center"


def get_distance_message(box_height, frame_height):
    """
    Bounding box ki height ke basis par
    approximate distance category batata hai.

    Note: Ye actual distance in meters nahi hai.
    """

    if frame_height <= 0:
        raise ValueError("Frame height must be greater than zero")

    if box_height <= 0:
        raise ValueError("Box height must be greater than zero")

    if box_height > frame_height:
        raise ValueError("Box height cannot exceed frame height")

    ratio = box_height / frame_height

    if ratio > 0.5:
        return "very close"

    elif ratio > 0.25:
        return "near"

    else:
        return "far"
