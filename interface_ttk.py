import tkinter as tk
from tkinter import ttk




#---Main Functions----#

def calculate(figure):
    
    print(f"Calculating {figure}... ")
    
def click_button(value):
    actual_input = data_entry_var.get()
    data_entry_var.set(actual_input + str(value))


def back():
    data_entry_var.set('')
    
    
def calculate():
    try: 
        result = eval(data_entry_var.get())
        data_entry_var.set(result)
    except:
        data_entry_var.set('ERROR')



def go_back(destiny):
    destiny.tkraise()
    

#-------------#

root = tk.Tk()
root.title("Geometry Calculator")
root.resizable(False, False)
root.geometry('300x410')



data_entry_var  = tk.StringVar()  #Entrada de datos

entry           = tk.Entry(
    root, 
    textvariable = data_entry_var, 
    font = ('Arial', 18), 
    justify = "right", 
    bd = 8)

entry.grid(
    row = 0, 
    column = 0,
    columnspan = 4,
    ipadx = 8, 
    ipady = 8, 
    pady = 10)

#---Main Container---#

container = ttk.Frame(root)
container.grid(row = 1, column = 0, columnspan = 4)

#---FRAMES----#

main_frame             = ttk.Frame(root, padding = 20)
figures_2d_frame       = ttk.Frame(root, padding = 20)
triangle_rec_2d_frame  = ttk.Frame(root, padding = 20)
rectangle_2d_frame     = ttk.Frame(root, padding = 20)
trapeze_2d_frame       = ttk.Frame(root, padding = 20)
circle_2d_frame        = ttk.Frame(root, padding = 20)
diamond_2d_frame       = ttk.Frame(root, padding = 20)
figures_3d_frame       = ttk.Frame(root, padding = 20)
sphere_3d_frame        = ttk.Frame(root, padding = 20)
cube_3d_frame          = ttk.Frame(root, padding = 20)
cylinder_3d_frame      = ttk.Frame(root, padding = 20)
square_pyra_3d_frame   = ttk.Frame(root, padding = 20)


def show(frame):
    
    for f in (main_frame,
              figures_2d_frame,
              figures_3d_frame,
              triangle_rec_2d_frame,
              rectangle_2d_frame,
              trapeze_2d_frame,
              circle_2d_frame,
              diamond_2d_frame, 
              sphere_3d_frame,
              cylinder_3d_frame, 
              cube_3d_frame,
              square_pyra_3d_frame):
        frame.grid(row = 0, column = 0, sticky = "nsew")
    
    

#---Main Menu----#


main_frame.grid()
ttk.Label(
    main_frame,
          text = "---Main Menu----").grid(
              column = 0, 
              row = 0, 
              columnspan = 2, 
              pady= (0, 10))
ttk.Button(
    main_frame, 
           text = "2D Figures", 
           command= lambda: show(figures_2d_frame)).grid(
            column = 0, 
            row= 1, 
            pady = 4)
ttk.Button(
    main_frame, 
           text = "3D Figures", 
           command= lambda: show(figures_3d_frame)).grid(
               column = 0,
               row= 2, 
               pady = 4)
ttk.Button(
    main_frame, 
           text = "EXIT", 
           command = root.destroy).grid(
               column = 0,
                row = 3,
                pady = 4)


#---Menu 2D----#


ttk.Label(
    figures_2d_frame, 
          text = "--- 2D Figures Menu ---").grid(
              column = 0, 
              row = 0, 
              columnspan = 2, 
              pady = (0, 10))
          
#Triangle 2D Figure
          
ttk.Button(
    figures_2d_frame,
    text = "Triangle",
    command = lambda: show(triangle_rec_2d_frame)).grid(
        column = 0,
        row = 1, 
        pady = 4)
ttk.Button(
    triangle_rec_2d_frame,
    text = "Go Back",
    command = lambda: show(figures_2d_frame)).grid(
        column = 0,
        row = 0,
        pady = 4)



# btn_go_back = tk.Button(triangle_rec_2d_frame,
#                         text = "Go Back",
#                         command = lambda: go_back(figures_2d_frame))

 

#Rectangle 2D Figure
ttk.Button(
    figures_2d_frame,
    text = "Rectangle", 
    command = lambda: show(rectangle_2d_frame)).grid(
        column = 1,
        row = 1,
        pady = 4)

ttk.Label
    
    
#Trapeze 2D Figure    
ttk.Button(
    figures_2d_frame,
    text = "Trapeze", 
    command = lambda: show(trapeze_2d_frame)).grid(
        column = 0,
        row = 2,
        pady = 4)
 
    
#Circle 2D Figure   
ttk.Button(
    figures_2d_frame,
    text = "Circle", 
    command = lambda: show(circle_2d_frame)).grid(
        column = 1,
        row = 2,
        pady = 4)

#Diamond 2D Figure
ttk.Button(
    figures_2d_frame,
    text = "Diamond",
    command = lambda: show(diamond_2d_frame)).grid(
        column = 0,
        row = 3,
        pady = 4)
    
 
#Back Button    
ttk.Button(
    figures_2d_frame,
    text = "Go Back",
    command = lambda: show(main_frame)).grid(
        column = 1,
        row = 3,
        pady = 4)


#---Menu 3D----#


ttk.Label(
    figures_3d_frame, 
    text = "--- 3D Figures Menu ---").grid(
        column = 0, 
        row = 0, 
        columnspan = 2, 
        pady = (0, 10))
ttk.Button(figures_3d_frame, 
           text = "Sphere", 
           command = lambda: calculate("Sphere")).grid(
               column = 0, 
               row = 1, 
               pady = 4)
ttk.Button(figures_3d_frame,
           text = "Cube", 
           command = lambda: calculate("Cube")).grid(
               column = 1, 
               row = 1, 
               pady = 4)
ttk.Button(figures_3d_frame,
           text = "Cylinder", 
           command = lambda: calculate("Cylinder")).grid(
               column = 0, 
               row = 2, 
               pady = 4)
ttk.Button(figures_3d_frame, 
           text = "Square Pyramid", 
           command = lambda: calculate("Square Pyramid")).grid(
               column = 1,
               row = 2, 
               pady = 4)
ttk.Button(figures_3d_frame, 
           text = "Go Back", 
           command = lambda: show(main_frame)).grid(
               column = 0,
               row = 3,
               columnspan = 2,
               pady = 4)


root.mainloop()

 