
import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation




print(dir(board))

keyboard = KMKKeyboard()

keyboard.col_pins = (board.GP3, board.GP4)
keyboard.row_pins = (board.GP2, board.GP1)

keyboard.diode_orientation = DiodeOrientation.COL2ROW


# TODO: add OLED display



keyboard.keymap = [
    [
        
        # switches
              KC.w, 
        KC.a, KC.s, KC.d,
    ],
]


if __name__ == '__main__':
    keyboard.go()