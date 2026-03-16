class Title:
    def __init__ (self, text: str):
        self.text = text
        self.align = "center"
        self.font = "Arial"
        self.fontSize = 14
        self.color = "black"

    def set_align(self, align: str):
        self.align = align

    def set_font(self, font: str):
        self.font = font

    def set_fontSize(self, fontSize: int):
        self.fontSize = fontSize

    def set_color(self, color: str):
        self.color = color

class Data:
    def __init__ (self, categories: list):
        self.categories = categories
        self.start = 0

    def set_start(self, start: int):
        self.start = start

class CategorySeparation:
    def __init__ (self):
        self.color = "black"
        self.width = 0

    def set_color(self, color: str):
        self.color = color

    def set_width(self, width: int):
        self.width = width

class CategoryLabels:
    def __init__ (self):
        self.position = "on"

    def set_position(self, position: str):
        self.position = position

class TickMarks:
    def __init__ (self):
        self.tickCount = 10
        self.position = "bottom"

    def set_tickCount(self, tickCount: int):
        self.tickCount = tickCount

    def set_position(self, position: str):
        self.position = position

    

class ValueIndicator:
    def __init__ (self, value: float, title: str):
        self.value = value
        self.title = title
        self.overlap = False

    def set_value(self, value: int):
        self.value = value

    def set_title(self, title: str):
        self.title = title

    def set_overlap(self, overlap: bool):
        self.overlap = overlap