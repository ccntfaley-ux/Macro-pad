import board

from kmk.kmk_keyboard import KMKKeyboard as _KMKKeyboard
from kmk.scanners import DiodeOrientation


class KMKKeyboard(_KMKKeyboard):
    keyboard.col_pins = (board.GP3, board.GP4)
    keyboard.row_pins = (board.GP2, board.GP1)

    keyboard.diode_orientation = DiodeOrientation.COL2ROW