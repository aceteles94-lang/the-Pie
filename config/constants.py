from enum import Enum


class InputEvent(str, Enum):
    UP = "up"
    DOWN = "down"
    SELECT = "select"
    BACK = "back"
    EXIT = "exit"
    NONE = "none"


NAV_LABELS = {
    InputEvent.UP: "Up",
    InputEvent.DOWN: "Down",
    InputEvent.SELECT: "Select",
    InputEvent.BACK: "Back",
}
