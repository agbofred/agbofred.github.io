from pgl import GWindow, GPolygon


size = 800

gw = GWindow(size, size)

angle = GPolygon()
angle.add_vertex(0,0)
angle.add_polar_edge(100, 60)
angle.add_polar_edge(100, -60)
angle.add_polar_edge(200, 90)



gw.add(angle, gw.get_width()//2, gw.get_height()//2)
