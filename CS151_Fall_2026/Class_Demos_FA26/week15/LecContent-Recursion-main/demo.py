from pgl import GWindow, GRect

size = 800

gw = GWindow(size, size)

def sqaure(x, y, sq_size):
    new_size = sq_size /3
    rect = GRect(x + new_size, y + new_size, new_size, new_size)
    rect.set_filled(True)
    gw.add(rect)
    
    # recursive part 
    if new_size > 2:
        sqaure(x,y, new_size)
        sqaure(x + new_size, y, new_size)
        sqaure(x + 2* new_size, y, new_size)
        sqaure(x,y + new_size, new_size)
        # sqaure(x + new_size, y, new_size)
        sqaure(x + 2* new_size, y + new_size, new_size)
        
        sqaure(x, y + 2 * new_size, new_size)
        sqaure(x + new_size, y + 2 * new_size, new_size)
        sqaure(x + 2* new_size, y + 2 * new_size, new_size)
        
    if new_size < 40:
        rect.set_fill_color("#053926")
    else:
        rect.set_fill_color("Forest Green")

sqaure(0,0, size)