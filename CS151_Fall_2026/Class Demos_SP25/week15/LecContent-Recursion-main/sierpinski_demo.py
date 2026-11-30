from pgl import GWindow, GRect

size = 800

gw = GWindow(size, size)
def square(x,y, sq_size):
    new_size = sq_size / 3
    rect = GRect(x + new_size, y+new_size, new_size, new_size)
    rect.set_filled(True)
    
    gw.add(rect)
    
    if new_size > 2:
        square(x,y, new_size)
        square(x + new_size, y, new_size)
        square(x + 2 * new_size, y, new_size)
        square(x, y + new_size, new_size)
        square(x + 2 * new_size, y + new_size, new_size)
        square(x,y + 2 * new_size, new_size)
        square(x + new_size, y + 2 * new_size, new_size)
        square(x + 2 * new_size, y + 2 * new_size, new_size)
       
    if new_size < 40:
        rect.set_fill_color("#053926")
    else:
        rect.set_fill_color("Forest Green")
        # square(x, y + 2 * new_size, new_size)
        # square(x + new_size, y + 2* new_size, new_size)
        # square(x + 2 * new_size, y + 2 * new_size, new_size)
        
square(0,0, size)