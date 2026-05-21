import tkinter as tk
from math import sin, cos, atan2, pi
from random import randint

#constants
WIDTH = 600
HEIGHT = 500
population = 700

#variables
delay = 1
running = True

#classes
class Place(tk.Frame):
    import tkinter as t
    speed = 1
    def __init__(self, master=None, cnf={}, **kw):
        super().__init__(master, cnf, **kw)
        self._items = {}
        self.canvas = self.t.Canvas(self)
        self.canvas.pack()
        bg = None
        for i in ("bg", "background", "Background", "backGround", "BackGround"):
            bg = bg or kw.get(i, None)
        if bg is None:
            bg = "black"
        self.canvas["bg"] = bg
        self.canvas["width"] = self["width"]
        self.canvas["height"] = self["height"]
        self.messages = [] # крики букашек сохранённые из предыдущего шага

    def add(self, obj): # добавление объекта в пространство и возврат идентификатора объекта для управления им
        iden = id(obj)
        self._items[iden] = (obj, self.canvas.create_oval(obj.x - obj.radius, obj.y - obj.radius, obj.x + obj.radius, obj.y + obj.radius, fill=obj.color))
        return iden

    def rm(self, iden): # удаление объекта по идентиикатору
        try:
            self.canvas.delete(self._items[iden][1])
            del self._items[iden]
        except KeyError: # в случае несуществования объекта с указанным идентификатором
            pass # ничего не делать

    __update__ = compile("b.update(list(filter(lambda x: ((x['x'] - b.x)**2 + (x['y'] - b.y)**2)**0.5 <= b.sound_radius, self.messages)))", "update", "eval") # вызов обновления у букашки и передача ей списка криков находящихся на разстоянии меньшем, чем в аттрибуте букашки `sound_radius`

    def step(self):
        new_messages = [] # крики букашек
        for i in self._items.values(): # пробежаться по всем объектам пространства
            b = i[0] # сам объект
            if self.messages and b.listening: # если букашка случает и есть крики
                add = eval(self.__update__, {"b": b, "self": self, "new_messages": new_messages}) # крик полученный от букашки из метода `update`
                if add: # если букашка закричала
                    new_messages.append(add) # довабить в крики
                self.canvas.coords(i[1], b.x - b.radius, b.y - b.radius, b.x + b.radius, b.y + b.radius) # переместить кружок в соответстующие координаты
                self.canvas.itemconfig(i[1], fill = b.color) # и задать ей нужный цвет
                # далее идёт код должный более быстрым способом отвильтровывать крики, но почему-то неработающий
                """tmp = self.messages
                stack = []
                l = 0
                r = len(tmp)
                while len(tmp[l:r]) > 1:
                    if b.x - b.sound_radius <= tmp[(l+r)//2]["x"] <= b.x + b.sound_radius:
                        stack.append((l+r)//2)
                    if tmp[(l+r)//2]['x'] > b.x + b.sound_radius:
                        r = (l+r)//2
                    elif tmp[(l+r)//2]['x'] <= b.x + b.sound_radius:
                        l = (l+r)//2

                if len(tmp) == 1 and ((tmp[0]["x"] - b.x)**2 + (tmp[0]["y"] - b.y)**2)**0.5 <= b.sound_radius:
                    stack = [0]

                if len(stack) == 0:
                    add = b.update([])
                    if add:
                        new_messages.append(add)
                    self.canvas.coords(i[1], b.x - b.radius, b.y - b.radius, b.x + b.radius, b.y + b.radius)
                    #print("continue 1")
                    continue
                elif len(stack) == 1:
                    right = stack[0] + 1
                else:
                    right = max(*stack) + 1

                stack = []
                l = 0
                r = len(tmp)
                while len(tmp[l:r]) > 1:
                    if b.x - b.sound_radius <= tmp[(l+r)//2]["x"] <= b.x + b.sound_radius:
                        stack.append((l+r)//2)
                    if tmp[(l+r)//2]['x'] >= b.x - b.sound_radius:
                        r = (l+r)//2
                    elif tmp[(l+r)//2]['x'] < b.x - b.sound_radius:
                        l = (l+r)//2
                if len(tmp) == 1 and ((tmp[0]["x"] - b.x)**2 + (tmp[0]["y"] - b.y)**2)**0.5 <= b.sound_radius:
                    stack = [0]

                if len(stack) == 0:
                    add = b.update([])
                    if add:
                        new_messages.append(add)
                    self.canvas.coords(i[1], b.x - b.radius, b.y - b.radius, b.x + b.radius, b.y + b.radius)
                    #print("continue 2")
                    continue
                elif len(stack) == 1:
                    left = stack[0]
                else:
                    left = min(*stack)

                tmp = self.messages[left:right]
                stack = []
                l = 0
                r = len(tmp)
                #print(f"{r=}, {self.messages=}, {left=}, {right=}")
                while len(tmp[l:r]) > 1:
                    if b.y - b.sound_radius <= tmp[(l+r)//2]["y"] <= b.y + b.sound_radius:
                        stack.append((l+r)//2)
                    if tmp[(l+r)//2]['y'] > b.y + b.sound_radius:
                        r = (l+r)//2
                    elif tmp[(l+r)//2]['y'] <= b.y + b.sound_radius:
                        l = (l+r)//2
                if len(tmp) == 1 and ((tmp[0]["x"] - b.x)**2 + (tmp[0]["y"] - b.y)**2)**0.5 <= b.sound_radius:
                    stack = [left]

                if len(stack) == 0:
                    add = b.update([])
                    if add:
                        new_messages.append(add)
                    self.canvas.coords(i[1], b.x - b.radius, b.y - b.radius, b.x + b.radius, b.y + b.radius)
                    #print("continue 3")
                    continue
                elif len(stack) == 1:
                    right = stack[0] + 1
                else:
                    right = max(*stack) + 1

                stack = []
                l = 0
                r = len(tmp)
                while len(tmp[l:r]) > 1:
                    if b.y - b.sound_radius <= tmp[(l+r)//2]["y"] <= b.y + b.sound_radius:
                        stack.append((l+r)//2)
                    if tmp[(l+r)//2]['y'] >= b.y - b.sound_radius:
                        r = (l+r)//2
                    elif tmp[(l+r)//2]['y'] < b.y - b.sound_radius:
                        l = (l+r)//2
                if len(tmp) == 1 and ((tmp[0]["x"] - b.x)**2 + (tmp[0]["y"] - b.y)**2)**0.5 <= b.sound_radius:
                    stack = [left]

                if len(stack) == 0:
                    add = b.update([])
                    if add:
                        new_messages.append(add)
                    self.canvas.coords(i[1], b.x - b.radius, b.y - b.radius, b.x + b.radius, b.y + b.radius)
                    #print("continue 4")
                    continue
                elif len(stack) == 1:
                    left = stack[0]
                else:
                    left = min(*stack)

                stack = []
                for m in self.messages[left:right]:
                    if ((m["x"] - b.x)**2 + (m["y"] - b.y)**2)**0.5 <= b.sound_radius:
                        stack.append(m)
                add = b.update(stack)
                try:
                    pass
                    #print("stack", ((tmp[1]['x'] - b.x)**2 + (tmp[1]['y'] - b.y)**2)**0.5 <= b.sound_radius,tmp[left:right])
                except IndexError:
                    pass
                if add:
                    new_messages.append(add)"""
            else: # если криков нет или букашка никого не слушает
                add = b.update([])
                if add:
                    new_messages.append(add)

            self.canvas.coords(i[1], b.x - b.radius, b.y - b.radius, b.x + b.radius, b.y + b.radius)
            self.canvas.itemconfig(i[1], fill = b.color)
        self.messages = new_messages # кохранить крики для следующего шага
        #self.messages.sort(key=lambda x: x["x"]*1000000 + x["y"])

class Agent:
    speed = 3
    left = 0
    up = 0
    right = WIDTH
    down = HEIGHT
    sound_radius = 15
    listening = True
    def __init__(self, x, y, direct, A, B, current, count1, count2, speed, radius, color="grey"):
        if current not in (A, B) and current not in (0, 1):
            raise ValueError("current должен быть ссылкой на A, B или числом 0 или 1!")
        self.x, self.y, self.dir = x, y, direct
        self.A, self.B = A, B
        self.current = current if current in (A, B) else (A, B)[current] # устаносить текущую цель
        if self.current is A: # устрановить соответствующий цвет
            self.color = "red"
        elif self.current is B:
            self.color = "green"
        self.count1, self.count2 = count1, count2 # установить счётчики до целей
        self.radius = radius
        self.speed = speed
        #self.color = color

    def update(self, messages):
        #print(self.color, *[(i['x'], i['y']) for i in messages], sep='\n')
        self.x += self.speed * cos(self.dir*(pi/180)) # выполнить перемещение
        self.y -= self.speed * sin(self.dir*(pi/180))
        self.dir += randint(-100, 100) / 100 # повернуть в случайном направлении
        if self.x > self.right: # отскочить от границ
            self.x = self.right
            self.dir -= 180
        if self.x < self.left:
            self.x = self.left
            self.dir += 180
        if self.y > self.down:
            self.y = self.down
            self.dir -= 180
        if self.y < self.up:
            self.y = self.up
            self.dir += 180
        # увеличить счётчики
        self.count1 += 1#self.speed
        self.count2 += 1#self.speed
        condition = False

        for m in messages: # установить счётчики в услышанные значения, если они меньше, и повернуться в сторону крика
            if m["content"][0] < self.count1:
                self.count1 = m["content"][0]
                condition = True
                if self.current is self.A:
                    #print("changet to A")
                    self.dir = atan2(-m["y"] + self.y, -m['x'] + self.x)*(-180/pi) + 180#+90# + 180
            if m["content"][1] < self.count2:
                self.count2 = m["content"][1]
                condition  = True
                if self.current is self.B:
                    self.dir = atan2(-m['y'] + self.y, -m['x'] + self.x)*(-180/pi) + 180#+90# + 180
                    #print("changed to B")

        for i in self.A:
            if ((i.x - self.x)**2 + (i.y - self.y)**2)**0.5 < i.radius:
                if self.current == self.A:
                    self.dir += 180
                self.count1 = 0
                self.current = self.B
                self.color = "green"
                cndition = True
                break
        for i in self.B:
            if ((i.x - self.x)**2 + (i.y - self.y)**2)**0.5 < i.radius:
                if self.current in (self.B, C):
                    self.dir -= 180
                self.count2 = 0
                self.current = self.A
                self.color = "red"
                condition = True
                break

        #if self.current is self.A:
        #    self.color = "green"
        #elif self.current is self.B:
        #    self.color = "red"
        # крикнуть о смоём положении и о своих счётчиках
        return {"x": self.x, "y": self.y, "content": (self.count1 + self.sound_radius/self.speed, self.count2 + self.sound_radius/self.speed)}# if condition else {}

class Punct:
    listening = False
    def __init__(self, x, y, radius, color):
        self.x, self.y = x, y
        self.radius = radius
        self.color = color

    def update(self, messages):
        pass


#functions

#setup
root = tk.Tk()
root.title("орущия букашки 0d")
place = Place(root, width=WIDTH, height=HEIGHT)
place.pack()

A = Punct(100, 100, 10, "red")
B = Punct(500, 450, 10, "green")
C = Punct(WIDTH//3, 400, 10, "yellow")

#agent1 = Agent(100, 200, 90, A, B, A, 10, 10, 3, "green")
#agent2 = Agent(150, 200, 90, A, B, A, 20, 20, 3, "red")
#agent3 = Agent(00, 00, 0, A, B, A, 0, 0, 3, "blue")
#agent3.speed = 0.1

#agent3_id = place.add(agent3)
#agent1_id = place.add(agent1)
#agent2_id = place.add(agent2)

#A = Punct(100, 100, 10, "red")
#B = Punct(300, 70, 10, "green")

place.add(A)
place.add(B)
#place.add(C)

for i in range(population):
    place.add(Agent(randint(0, WIDTH), randint(0, HEIGHT), randint(0, 359), [A], [B], randint(0, 1), randint(100, 1000), randint(0, 1000), randint(200, 300)/100, 2))

f = lambda: (place.step() if running else None, "print(\"items\", *[(i['x'], i['y']) for i in place.messages])", root.after(delay, f))
root.after(delay, f)
#place.step()
#place.step()
#print(*[(i['x'], i['y']) for i in place.messages], sep="\n")

root.bind("<Escape>", lambda event: root.destroy())
root.bind("<space>", lambda event: exec("global running; running = not running"))

#loop
if __name__ == "__main__":
    tk.mainloop()
