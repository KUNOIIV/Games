from tkinter import Tk, Canvas, mainloop

root = Tk()
root.title("Tiny Snake - Arrow Keys")
canvas = Canvas(root, width=300, height=300, bg='black')
canvas.pack()

# Snake starts as three green blocks
snake = [[50, 150], [40, 150], [30, 150]]   # [x, y] positions
direction = [10, 0]                                 # start moving right

def move():
    global direction
    
    # Move head
    head_x, head_y = snake[0]
    new_head = [head_x + direction[0], head_y + direction[1]]
    
    # Wrap around screen
    new_head[0] = new_head[0] % 300
    new_head[1] = new_head[1] % 300
    
    # Add new head + remove tail
    snake.insert(0, new_head)
    snake.pop()
    
    # Draw everything
    canvas.delete('all')
    for segment in snake:
        canvas.create_rectangle(segment[0], segment[1],
                              segment[0]+10, segment[1]+10,
                              fill='lime', outline='darkgreen')
    
    # Loop every 100 ms
    root.after(100, move)

 # Arrow keys change direction
def change_dir(event):
    global direction
    if event.keysym == 'Up':    direction = [0, -10]
    if event.keysym == 'Down':  direction = [0, 10]
    if event.keysym == 'Left':  direction = [-10, 0]
    if event.keysym == 'Right': direction = [10, 0]

root.bind('<Up>',    change_dir)
root.bind('<Down>',  change_dir)
root.bind('<Left>',  change_dir)
root.bind('<Right>', change_dir)

move()          # start the game
mainloop()