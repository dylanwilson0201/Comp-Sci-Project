import tkinter as tk
import pickle
from tkinter import messagebox
from datetime import datetime

#Theme Constants
BG_COLOR = "#5DADE2"      # Cyan
LABELBG_COLOR = "#5DADE2" # Cyan
BTN_COLOR = "#BDC3C7"     # Light Grey
TEXT_COLOR = "#FFFFFF"    # White
BTN_TEXT = "#000000"      # Black

def apply_theme(window):
    window.configure(bg=BG_COLOR)

class Player:
    def __init__(self, playerid, fname, sname, DOB, order, bowling):
        self.playerid = playerid
        self.fname = fname
        self.sname = sname
        self.DOB = DOB
        self.order = order
        self.bowling = bowling

    def setplayer(self,fname, sname, DOB, order, bowling):
        self.fname = fname
        self.sname = sname
        self.DOB = DOB
        self.order = order
        self.bowling = bowling
    def getplayer(self):
        the_player = [self.playerid, self.fname, self.sname, self.DOB, self.order, self.bowling]
        return the_player
    

class innings:
        def __init__(self, inningsid, playerid, runs, balls, date):
            self.inningsid = inningsid
            self.playerid = playerid
            self.runs = runs
            self.balls = balls
            self.date = date
    
        def setinnings(self, inningsid, playerid, runs, balls, date):
            self.inningsid = inningsid
            self.playerid = playerid
            self.runs = runs
            self.balls = balls
            self.date = date

        def getinnings(self):
            the_innings = [self.inningsid, self.playerid, self.runs, self.balls, self.date]
            return the_innings
        
class spell:
        def __init__(self, spellid, playerid, wickets, balls, runs_against, date):
            self.spellid = spellid
            self.playerid = playerid
            self.wickets = wickets
            self.balls = balls
            self.runs_against = runs_against
            self.date = date
    
        def setspell(self, spellid, playerid, wickets, balls, runs_against, date):
            self.spellid = spellid
            self.playerid = playerid
            self.wickets = wickets
            self.balls = balls
            self.runs_against = runs_against
            self.date = date

        def getspell(self):
            the_spell = [self.spellid, self.playerid, self.wickets, self.balls, self.runs_against, self.date]
            return the_spell

def newplayer():
    winplayer = tk.Tk()
    apply_theme(winplayer)
    winplayer.title("Create Player")
    the_captions = ["Firstname", "Surname", "DOB", "Order", "Bowling"]
    player_details = []
    for i in range(len(the_captions)):
        label = tk.Label(winplayer, text = the_captions[i],bg = LABELBG_COLOR)
        label.grid(row = i, column = 0, padx = 10, pady= 10)
        entry = tk.Entry(winplayer)
        player_details.append(entry)
        entry.grid(row = i, column = 1, padx = 10, pady= 10)
    save = tk.Button(winplayer, text = "Save", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: save_player(player_details, winplayer))
    save.grid(row = i+1, column = 0, padx = 10, pady = 10)
    back_button = tk.Button(winplayer, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: back_to_menu1(winplayer))
    back_button.grid(row = i+1, column = 1, padx = 10, pady = 10)
    winplayer.mainloop()

#Innings
def newinnings():
    wininnings = tk.Tk()
    apply_theme(wininnings)
    wininnings.title("Create Innings")
    with open("player.pkl", 'rb') as file:
            player_objects = list(pickle.load(file))
    
    player_list = []
    for i in range(len(player_objects)):
        player_list.append(player_objects[i].getplayer())
    scrollbar = tk.Scrollbar(wininnings, orient=tk.VERTICAL)
    listboxinnings = tk.Listbox(wininnings, yscrollcommand=scrollbar.set, height=15, width=60, exportselection=False)
    listboxinnings.config(bg="#2E4053", fg="white", selectbackground="#5DADE2", selectforeground="black")
    scrollbar.config(command=listboxinnings.yview)
    for i in range(len(player_list)):
        listboxinnings.insert(tk.END, player_list[i])
    listboxinnings.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    the_captions = ["runs", "balls", "date"]
    innings_details = []
    for i in range(len(the_captions)):
        label = tk.Label(wininnings, text = the_captions[i],bg = LABELBG_COLOR)
        label.pack()
        entry = tk.Entry(wininnings)
        innings_details.append(entry)
        entry.pack()
    save = tk.Button(wininnings, text = "Save", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: save_innings(player_objects, listboxinnings,innings_details, wininnings))
    save.pack()
    back_button = tk.Button(wininnings, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT,  command = lambda: back_to_menu1(wininnings))
    back_button.pack()
    wininnings.mainloop()

def save_innings(player_objects, listboxinnings, innings_details, wininnings):

    try:
        index = listboxinnings.curselection()[0]
    except IndexError:
        messagebox.showerror("Error", "Please select a player")
        return

    player_id = player_objects[index].playerid

    runs = innings_details[0].get().strip()
    balls = innings_details[1].get().strip()
    date = innings_details[2].get().strip()

    # ---- VALIDATION ----
    if not runs or not balls or not date:
        messagebox.showerror("Error", "All fields are required")
        return

    # Check runs and balls are integers
    if not runs.isdigit() or not balls.isdigit():
        messagebox.showerror("Error", "Runs and Balls must be numbers")
        return

    runs = int(runs)
    balls = int(balls)

    if runs < 0 or balls <= 0:
        messagebox.showerror("Error", "Runs must be >= 0 and Balls must be > 0")
        return

    # Validate date format (DD/MM/YYYY)
    try:
        datetime.strptime(date, "%d/%m/%Y")
    except ValueError:
        messagebox.showerror("Error", "Date must be in DD/MM/YYYY format")
        return

    # Save
    try:
        with open("innings.pkl", "rb") as f:
            my_innings = list(pickle.load(f))
            inningsid = my_innings[-1].inningsid + 1
    except:
        my_innings = []
        inningsid = 0

    temp = innings(inningsid, player_id, runs, balls, date)
    my_innings.append(temp)

    with open("innings.pkl", "wb") as f:
        pickle.dump(my_innings, f)

    print("saved")
    messagebox.showinfo("Confirmation", "Saved successfully")


def  editdeleteinnings():
    edit_innings = tk.Tk()
    apply_theme(edit_innings)
    edit_innings.title("Edit or Delete Innings")
    with open("innings.pkl", "rb") as f:
            my_innings = list(pickle.load(f))
    all_innings = []
    for i in range(len(my_innings)): 
        the_innings = my_innings[i].getinnings()
        all_innings.append(the_innings)

    scrollbar = tk.Scrollbar(edit_innings, orient=tk.VERTICAL)
    listboxinnings = tk.Listbox(edit_innings, yscrollcommand=scrollbar.set, height=15, width=60, exportselection=False)
    listboxinnings.config(bg="#2E4053", fg="white", selectbackground="#5DADE2", selectforeground="black")
    scrollbar.config(command=listboxinnings.yview)
    for i in range(len(all_innings)):
        listboxinnings.insert(tk.END, all_innings[i])
    listboxinnings.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    delete = tk.Button(edit_innings, text = "Delete", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: delete_innings(listboxinnings, my_innings, edit_innings))
    delete.pack()
    edit = tk.Button(edit_innings, text = "Edit",  bg = BTN_COLOR, fg=BTN_TEXT,command = lambda: edit_the_innings(listboxinnings, my_innings, edit_innings))
    edit.pack()
    back_button = tk.Button(edit_innings, text = "Back",  bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: back_to_menu3(edit_innings))
    back_button.pack()
    edit_innings.mainloop()

def delete_innings(listboxinnings, my_innings, edit_innings):
    selected_index = listboxinnings.curselection()[0]
    my_innings.pop(selected_index)
    with open("innings.pkl", "wb") as f:
            pickle.dump(my_innings, f)
    print("innings deleted")
    edit_innings.destroy()
    editdeleteinnings()

def save_edited_innings(selected_index, my_innings, innings_details, winedit):
    inningsid = innings_details[0].get().strip()
    playerid = innings_details[1].get().strip()
    runs = innings_details[2].get().strip()
    balls = innings_details[3].get().strip()
    date = innings_details[4].get().strip()

    # VALIDATION
    if not inningsid or not playerid or not runs or not balls or not date:
        messagebox.showerror("Error", "All fields are required")
        return

    # Check numeric fields
    if not inningsid.isdigit() or not playerid.isdigit() or not runs.isdigit() or not balls.isdigit():
        messagebox.showerror("Error", "ID, Runs, and Balls must be numbers")
        return

    inningsid = int(inningsid)
    playerid = int(playerid)
    runs = int(runs)
    balls = int(balls)

    if runs < 0 or balls <= 0:
        messagebox.showerror("Error", "Runs must be >= 0 and Balls must be > 0")
        return

    # Validate date format
    try:
        datetime.strptime(date, "%d/%m/%Y")
    except ValueError:
        messagebox.showerror("Error", "Date must be in DD/MM/YYYY format")
        return

    # Update data
    my_innings[selected_index].setinnings(inningsid, playerid, runs, balls, date)

    with open("innings.pkl", "wb") as f:
        pickle.dump(my_innings, f)
    print("edited")
    messagebox.showinfo("Confirmation", "Saved successfully")
    winedit.destroy()
    buttons_board()
    


def edit_the_innings(listboxinnings, my_innings, edit_innings):
        selected_index = listboxinnings.curselection()[0] 
        the_sel_innings = my_innings[selected_index].getinnings()

        edit_innings.destroy()

        winedit = tk.Tk()
        apply_theme(winedit)
        winedit.title("Edit Innings")
        the_captions = ["inningsid", "playerid", "runs", "balls", "date"]
        innings_details = []
        for i in range(len(the_captions)):
            label = tk.Label(winedit, text = the_captions[i],bg = LABELBG_COLOR)                            
            label.grid(row = i, column = 0, padx = 10, pady= 10)              
            entry = tk.Entry(winedit)
            entry.delete(0, tk.END)
            entry.insert(0, the_sel_innings[i])
            innings_details.append(entry)
            entry.grid(row = i, column = 1, padx = 10, pady= 10)
        save = tk.Button(winedit, text = "Update", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: (save_edited_innings(selected_index, my_innings, innings_details, winedit)))
        save.grid(row = i+1, column = 0, padx = 10, pady = 10)
        back = tk.Button(winedit, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: back_to_edit_innings(winedit))
        back.grid(row = i+1, column = 1, padx = 10, pady = 10)
        winedit.mainloop()

#Bowling Spells 
def newspell():
    winspell = tk.Tk()
    apply_theme(winspell)
    winspell.title("Create Spell")
    with open("player.pkl", 'rb') as file:
            player_objects = list(pickle.load(file))
    
    player_list = []
    for i in range(len(player_objects)):
        player_list.append(player_objects[i].getplayer())
    scrollbar = tk.Scrollbar(winspell, orient=tk.VERTICAL)
    listboxspell = tk.Listbox(winspell, yscrollcommand=scrollbar.set, height=15, width=60, exportselection=False)
    listboxspell.config(bg="#2E4053", fg="white", selectbackground="#5DADE2", selectforeground="black")
    scrollbar.config(command=listboxspell.yview)
    for i in range(len(player_list)):
        listboxspell.insert(tk.END, player_list[i])
    listboxspell.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    the_captions = ["wickets", "balls", "runs against", "date"]
    spell_details = []
    for i in range(len(the_captions)):
        label = tk.Label(winspell, text = the_captions[i],bg = LABELBG_COLOR)
        label.pack()
        entry = tk.Entry(winspell)
        spell_details.append(entry)
        entry.pack()
    save = tk.Button(winspell, text = "Save", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: save_spell(player_objects, listboxspell,spell_details, winspell))
    save.pack()
    back_button = tk.Button(winspell, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT,  command = lambda: back_to_menu4(winspell))
    back_button.pack()
    winspell.mainloop()

def save_spell(player_objects, listboxspell,spell_details, winspell):

    #  Validate selection 
    selection_spell = listboxspell.curselection()
    
    if not selection_spell:
        messagebox.showerror("Selection Error", "Please select a player.")
        return

    index = selection_spell[0]
    player_id = player_objects[index].playerid

    # Get inputs
    wickets = spell_details[0].get().strip()
    balls = spell_details[1].get().strip()
    runs_against = spell_details[2].get().strip()
    date = spell_details[3].get().strip()

    # Validate empty fields 
    if not wickets or not balls or not runs_against or not date:
        messagebox.showerror("Input Error", "All fields must be filled.")
        return

    # Validate numeric fields
    if not wickets.isdigit() or not balls.isdigit() or not runs_against.isdigit():
        messagebox.showerror("Error", "Wickets,Balls and Runs against must be numbers")
        return

    #validate date
    try:
        datetime.strptime(date, "%d/%m/%Y")
    except ValueError:
        messagebox.showerror("Input Error", "Date must be in DD/MM/YYYY format.")
        return
    wickets = int(wickets)
    balls = int(balls)
    runs_against = int(runs_against)

    try:
        with open("spell.pkl", "rb") as f:
            my_spell = list(pickle.load(f))

        last_index = len(my_spell)-1
        spellid = my_spell[last_index].spellid + 1
        temp = spell(spellid, player_id, wickets, balls, runs_against, date)  
        my_spell.append(temp)

        with open("spell.pkl", "wb") as f:
            pickle.dump(my_spell, f)
            print("added")
            messagebox.showinfo("Confirmation", "Saved successfully")
    except:
            
        my_spell = []
        spellid = 0
        temp = spell(spellid, player_id, wickets, balls, runs_against, date)
        my_spell.append(temp)
        with open("spell.pkl", "wb") as f:
            pickle.dump(my_spell, f)
        print("created")
        messagebox.showinfo("Confirmation", "Saved successfully")


def  editdeletespell():
    edit_spell = tk.Tk()
    apply_theme(edit_spell)
    edit_spell.title("Edit Spell")
    with open("spell.pkl", "rb") as f:
            my_spell = list(pickle.load(f))
    all_spell = []
    for i in range(len(my_spell)): 
        the_spell = my_spell[i].getspell()
        all_spell.append(the_spell)

    scrollbar = tk.Scrollbar(edit_spell, orient=tk.VERTICAL)
    listboxspell = tk.Listbox(edit_spell, yscrollcommand=scrollbar.set, height=15, width=60, exportselection=False)
    listboxspell.config(bg="#2E4053", fg="white", selectbackground="#5DADE2", selectforeground="black")
    scrollbar.config(command=listboxspell.yview)
    for i in range(len(all_spell)):
        listboxspell.insert(tk.END, all_spell[i])
    listboxspell.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    delete = tk.Button(edit_spell, text = "Delete", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: delete_spell(listboxspell, my_spell, edit_spell))
    delete.pack()
    edit = tk.Button(edit_spell, text = "Edit", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: edit_the_spell(listboxspell, my_spell, edit_spell))
    edit.pack()
    back_button = tk.Button(edit_spell, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT,  command = lambda: back_to_menu5(edit_spell))
    back_button.pack()
    edit_spell.mainloop()

def delete_spell(listboxspell, my_spell, edit_spell):
    selected_index = listboxspell.curselection()[0]
    my_spell.pop(selected_index)
    with open("spell.pkl", "wb") as f:
            pickle.dump(my_spell, f)
    print("spell deleted")
    edit_spell.destroy()
    editdeletespell()

def save_edited_spell(selected_index, my_spell, spell_details, edit_spell):
    spellid = spell_details[0].get().strip
    playerid = spell_details[1].get().strip
    wickets = spell_details[2].get().strip()
    balls = spell_details[3].get().strip()
    runs_against = spell_details[4].get().strip()
    date = spell_details[5].get().strip()


    # Validate empty fields 
    if not spellid or not playerid or not wickets or not balls or not runs_against or not date:
        messagebox.showerror("Input Error", "All fields must be filled.")
        return

    # Validate numeric fields
    if not spellid or not playerid or not wickets.isdigit() or not balls.isdigit() or not runs_against.isdigit():
        messagebox.showerror("Error", "ID, Wickets,Balls and Runs against must be numbers")
        return

    #validate date
    try:
        datetime.strptime(date, "%d/%m/%Y")
    except ValueError:
        messagebox.showerror("Input Error", "Date must be in DD/MM/YYYY format.")
        return
    wickets = int(wickets)
    balls = int(balls)
    runs_against = int(runs_against)

    spellid = my_spell[selected_index].spellid
    playerid = my_spell[selected_index].playerid

    my_spell[selected_index].setspell(spellid, playerid, wickets, balls, runs_against, date)

    with open("spell.pkl", "wb") as f:
                pickle.dump(my_spell, f)     
    print("edited")
    messagebox.showinfo("Confirmation", "Saved successfully")
    edit_spell.destroy()
    buttons_board()
    


def edit_the_spell(listboxspell, my_spell, edit_spell):
        selected_index = listboxspell.curselection()[0]
        the_sel_spell = my_spell[selected_index].getspell()

        edit_spell.destroy()

        wineditspell = tk.Tk()
        apply_theme(wineditspell)
        wineditspell.title("Edit Spell")
        the_captions = ["spellid", "playerid", "wickets", "balls", "runs against", "date"]
        spell_details = []
        for i in range(len(the_captions)):
            label = tk.Label(wineditspell, text = the_captions[i],bg = LABELBG_COLOR)                            
            label.grid(row = i, column = 0, padx = 10, pady= 10)              
            entry = tk.Entry(wineditspell)
            entry.delete(0, tk.END)
            entry.insert(0, the_sel_spell[i])
            spell_details.append(entry)
            entry.grid(row = i, column = 1, padx = 10, pady= 10)
        save = tk.Button(wineditspell, text = "Update", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: save_edited_spell(selected_index, my_spell, spell_details, wineditspell))
        save.grid(row = i+1, column = 0, padx = 10, pady = 10)
        Back = tk.Button(wineditspell, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: back_to_edit_spell(wineditspell))
        Back.grid(row = i+1, column = 1, padx = 10, pady = 10)
        wineditspell.mainloop()

def go_to_editinnings(but_board):
    but_board.destroy()
    editdeleteinnings()

def  go_to_createinnings(but_board):
    but_board.destroy()
    newinnings()

def go_to_createplayer(but_board):
    but_board.destroy()
    newplayer()
    
def go_to_editplayer(but_board):
    but_board.destroy()
    editdeleteplayer()

def go_to_createspell(but_board):
    but_board.destroy()
    newspell()

def go_to_editspell(but_board):
    but_board.destroy()
    editdeletespell()

def back_to_menu1(winplayer):
    winplayer.destroy()
    buttons_board()

def back_to_menu2(edit_player):
    edit_player.destroy()
    buttons_board()

def back_to_menu3(edit_innings):
    edit_innings.destroy()
    buttons_board()

def back_to_menu4(winspell):
    winspell.destroy()
    buttons_board()

def back_to_menu5(edit_spell):
    edit_spell.destroy()
    buttons_board()

def go_to_menu(loginpage):
    loginpage.destroy()
    buttons_board()

def go_to_login(but_board):
    but_board.destroy()
    login_page()

def back_to_edit_player(winplayer):
    winplayer.destroy()
    editdeleteplayer()

def back_to_edit_innings(winedit):
    winedit.destroy()
    editdeleteinnings() 

def back_to_edit_spell(wineditspell):
    wineditspell.destroy()
    editdeletespell()    

def save_player(player_details, winplayer):
    firstname = player_details[0].get().strip()
    secondname = player_details[1].get().strip()
    DOB = player_details[2].get().strip()
    order = player_details[3].get().strip()
    bowling = player_details[4].get().strip()

    errors = []

    # First name validation
    if not firstname.isalpha():
        errors.append("First name must contain only letters.")

    # Second name validation
    if not secondname.isalpha():
        errors.append("Second name must contain only letters.")

    # DOB validation (format: DD-MM-YYYY)
    try:
        datetime.strptime(DOB.strip(),"%d/%m/%Y")
    except ValueError:
        errors.append("DOB must be in format DD/MM/YYYY.")

    # Batting order validation (integer 1–11)
    if not order.isdigit() or not (1 <= int(order) <= 11):
        errors.append("Batting order must be a number between 1 and 11.")

    # Bowling style validation
    valid_bowling = ["fast","medium","spin"]
    if bowling.lower() not in valid_bowling:
        errors.append("Bowling must be: fast, medium or spin (lowercase)")

    # If there are errors, show them and stop
    if errors:
        for err in errors:
            messagebox.showerror("Input Error", "\n".join(errors))
        return

    # If validation passes, save player
    try:
        with open("player.pkl", "rb") as f:
            my_players = list(pickle.load(f))
            last_index = len(my_players) - 1
            playerid = my_players[last_index].playerid + 1

    except:
        my_players = []
        playerid = 0

    temp = Player(playerid, firstname, secondname, DOB, int(order), bowling)
    my_players.append(temp)

    with open("player.pkl", "wb") as f:
        pickle.dump(my_players, f)
        messagebox.showinfo("Confirmation", "Saved successfully")

def save_edited_player(player_details, winplayer, selected_index):
    firstname = player_details[1].get().strip() 
    secondname = player_details[2].get().strip()
    DOB = player_details[3].get().strip()
    order = player_details[4].get().strip()
    bowling = player_details[5].get().strip()

    errors = []

    # First name validation
    if not firstname.isalpha():
        errors.append("First name must contain only letters.")

    # Second name validation
    if not secondname.isalpha():
        errors.append("Second name must contain only letters.")

    # DOB validation (format: DD-MM-YYYY)
    try:
        datetime.strptime(DOB.strip(),"%d/%m/%Y")
    except ValueError:
        errors.append("DOB must be in format DD/MM/YYYY.")

    # Batting order validation (integer 1–11)
    if not order.isdigit() or not (1 <= int(order) <= 11):
        errors.append("Batting order must be a number between 1 and 11.")

    # Bowling style validation
    valid_bowling = ["fast","medium","spin"]
    if bowling.lower() not in valid_bowling:
        errors.append("Bowling must be: fast, medium or spin")

    # If there are errors, show them and stop
    if errors:
        for err in errors:
            messagebox.showerror("Input Error", "\n".join(errors))
        return

    # If validation passes, save edited player

    
    with open("player.pkl", "rb") as f:
            my_players = list(pickle.load(f))
    my_players[selected_index].setplayer(firstname, secondname, DOB, order, bowling)

    with open("player.pkl", "wb") as f:
        pickle.dump(my_players, f)
    messagebox.showinfo("Confirmation", "Saved successfully")
    winplayer.destroy()
    buttons_board()
    

def  editdeleteplayer():
    edit_player = tk.Tk()
    apply_theme(edit_player)
    edit_player.title("Edit or Delete Player")
    with open("player.pkl", "rb") as f:
            my_players = list(pickle.load(f))
    all_players = []
    for i in range(len(my_players)): 
        the_player = my_players[i].getplayer()
        all_players.append(the_player)

    scrollbar = tk.Scrollbar(edit_player, orient=tk.VERTICAL)
    listboxplay = tk.Listbox(edit_player, yscrollcommand=scrollbar.set, height=15, width=60, exportselection=False)
    listboxplay.config(bg="#2E4053", fg="white", selectbackground="#5DADE2", selectforeground="black")
    scrollbar.config(command=listboxplay.yview)
    for i in range(len(all_players)):
        listboxplay.insert(tk.END, all_players[i])
    listboxplay.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    delete = tk.Button(edit_player, text = "Delete", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: delete_player(listboxplay, my_players, edit_player))
    delete.pack()
    edit = tk.Button(edit_player, text = "Edit", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: edit_my_player(listboxplay, my_players, edit_player))
    edit.pack()
    back_button = tk.Button(edit_player, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT,  command = lambda: back_to_menu2(edit_player))
    back_button.pack()
    edit_player.mainloop()


def edit_my_player(listboxplay, my_players, edit_player):
    selected_index = listboxplay.curselection()[0]
    the_sel_player = my_players[selected_index].getplayer()
    edit_player.destroy()

    winplayer = tk.Tk()
    apply_theme(winplayer)
    winplayer.title("Edit Player")
    the_captions = ["playerid","Firstname", "Surname", "DOB", "order", "bowling"]
    player_details = []
    for i in range(len(the_captions)):
        label = tk.Label(winplayer, text = the_captions[i],bg = LABELBG_COLOR)
        label.grid(row = i, column = 0, padx = 10, pady= 10)
        entry = tk.Entry(winplayer)
        entry.delete(0, tk.END)
        entry.insert(0, the_sel_player[i])
        player_details.append(entry)
        entry.grid(row = i, column = 1, padx = 10, pady= 10)
    save = tk.Button(winplayer, text = "update", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: save_edited_player(player_details, winplayer, selected_index))
    save.grid(row = i+1, column = 0, padx = 10, pady = 10)
    back = tk.Button(winplayer, text = "Back", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: back_to_edit_player(winplayer))
    back.grid(row = i+1, column = 1, padx = 10, pady = 10)
    winplayer.mainloop()


def delete_player(listbox, my_players, edit_player):
    selected_index = listbox.curselection()[0]
    my_players.pop(selected_index)
    with open("player.pkl", "wb") as f:
            pickle.dump(my_players, f)
    print("player deleted")
    edit_player.destroy()
    editdeleteplayer()


def buttons_board():
    but_board = tk.Tk()
    apply_theme(but_board)
    but_board.title("Menu")
    but_board.geometry("300x600")
    
    menu_label = tk.Label(but_board, text="Menu",bg = LABELBG_COLOR, font=("Arial", 30, "bold"))
    menu_label.pack(padx = 20, pady = 20)
    
    new_player = tk.Button(but_board, text = "Create Player", bg = BTN_COLOR, fg=BTN_TEXT,  command = lambda:  go_to_createplayer(but_board))
    new_player.pack(padx = 20, pady = 20)
    
    edit = tk.Button(but_board, text = "Edit or delete a Player",  bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: go_to_editplayer(but_board))
    edit.pack(padx = 20, pady = 20)
        
    new_innings = tk.Button(but_board, text = "Create innings", bg = BTN_COLOR, fg=BTN_TEXT,  command = lambda:  go_to_createinnings(but_board))
    new_innings.pack(padx = 20, pady = 20)
    
    edit_innings = tk.Button(but_board, text = "Edit or delete an innings", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: go_to_editinnings(but_board))
    edit_innings.pack(padx = 20, pady = 20)

    new_spell = tk.Button(but_board, text = "Create a bowling spell", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: go_to_createspell(but_board))
    new_spell.pack(padx = 20, pady = 20)

    edit_spell = tk.Button(but_board, text = "Edit or delete a spell", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: go_to_editspell(but_board))
    edit_spell.pack(padx = 20, pady = 20)
    
    logout = tk.Button(but_board, text = "Log Out", bg = BTN_COLOR, fg=BTN_TEXT, command = lambda: go_to_login(but_board))
    logout.pack(padx = 20, pady = 20)

    but_board.mainloop()

def login_page():
    # Dummy credentials
    VALID_USERNAME = "admin"
    VALID_PASSWORD = "1234"

    def login():
        username = entry_username.get()
        password = entry_password.get()

        if username == VALID_USERNAME and password == VALID_PASSWORD:
            messagebox.showinfo("Login Success", "Welcome!")
            go_to_menu(loginpage)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    # Create main window
    loginpage = tk.Tk()
    apply_theme(loginpage)
    loginpage.title("Login Page")
    loginpage.geometry("300x200")
    loginpage.resizable(False, False)

    # Title label
    title = tk.Label(loginpage, text="Login",bg = LABELBG_COLOR, font=("Arial", 16))
    title.pack(pady=10)

    # Username
    label_username = tk.Label(loginpage, text="Username",bg = LABELBG_COLOR)
    label_username.pack()
    entry_username = tk.Entry(loginpage)
    entry_username.pack(pady=5)

    # Password
    label_password = tk.Label(loginpage, text="Password",bg = LABELBG_COLOR)
    label_password.pack()
    entry_password = tk.Entry(loginpage, show="*")
    entry_password.pack(pady=5)

    # Login button
    btn_login = tk.Button(loginpage, text="Login",  bg = BTN_COLOR, fg=BTN_TEXT,command=login)
    btn_login.pack(pady=10)

    loginpage.mainloop()


login_page()

