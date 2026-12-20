import curses
from curses import wrapper
import socket
import time
import getpass

TOTAL_Y = 10
TOTAL_X = 62

hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)
whoami = getpass.getuser()

def ToCursesRgb(red, green, blue) -> tuple[int,int,int]:
    return (round(red * 1000 / 255), round(green * 1000 / 255), round(blue * 1000 / 255))

def ClearScreen(stdscr: curses.window):
     stdscr.erase()

def RefreshScreen(stdscr: curses.window):
    stdscr.refresh()

def DrawBorder(last_y,last_x,window: curses.window):
    border_pair = curses.color_pair(1)
    for x in range(last_x):
        window.addstr(0,x,"─",border_pair)
    #bottom border
    for x in range(last_x):
        window.addstr(last_y,x,"─",border_pair)
    #left border
    for y in range(last_y):
        window.addstr(y,0,"│",border_pair)
    #right border
    for y in range(last_y):
            window.addstr(y,last_x,"│",border_pair)
    window.addstr(0,0,"╭",border_pair)
    window.addstr(0,last_x,"╮",border_pair)
    window.addstr(last_y,0,"╰",border_pair)
    window.insstr(last_y,last_x,"╯",border_pair)
    #window.addstr(0,2," "+title+" ")

def InitColors():
    red,green,blue = ToCursesRgb(25, 16, 41)
    curses.init_color(20,red,green,blue) #bg
    red,green,blue = ToCursesRgb(172, 112, 184)
    curses.init_color(21,red,green,blue) # border
    red,green,blue = ToCursesRgb(50, 16, 94)
    curses.init_color(22,red,green,blue) # text
    curses.init_pair(1,21,20) #border
    curses.init_pair(2,22,20) #text

def DrawData(stdscr: curses.window):
     for y in range(TOTAL_Y-2):
        stdscr.addstr(y,2,f"{hostname}@{whoami}")
        stdscr.addstr(y,2,local_ip)
          

def Main(stdscr: curses.window):
    stdscr.clear()
    InitColors()
    stdscr.bkgd(" ",curses.color_pair(2))
    DrawBorder(TOTAL_Y-1,TOTAL_X-1,stdscr)
    RefreshScreen(stdscr)
    curses.curs_set(0)#invisable cursor

    #draw the data
    stdscr.addstr(1,2,f"{hostname}@{whoami}")
    stdscr.addstr(2,2,local_ip)
    stdscr.getch()

print(hostname)

wrapper(Main)
