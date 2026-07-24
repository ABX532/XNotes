import os
import curses
import subprocess
from pathlib import Path

notes_dir = Path.home() / ".xnotes"
notes_dir.mkdir(exist_ok=True)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')
clear_console()

def ascii_title():
    print("\033[93m")
    print(r"""
    ██╗  ██╗███╗   ██╗ ██████╗ ████████╗███████╗███████╗
    ╚██╗██╔╝████╗  ██║██╔═══██╗╚══██╔══╝██╔════╝██╔════╝
     ╚███╔╝ ██╔██╗ ██║██║   ██║   ██║   █████╗  ███████╗
     ██╔██╗ ██║╚██╗██║██║   ██║   ██║   ██╔══╝  ╚════██║
    ██╔╝ ██╗██║ ╚████║╚██████╔╝   ██║   ███████╗███████║
    ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝    ╚═╝   ╚══════╝╚══════╝ By ABX
    """)
    print("\033[0m")
ascii_title()

start_menu  = input("""\033[93m====================Welcome to XNotes!======================\033[0m
\033[36m1. Create New Note
2. See your notes
3. Exit\033[0m
\033[93m============================================================\033[0m
Select an option:""")

if start_menu == "1":
    clear_console()
    ascii_title()
    note_name = input("Enter a name for your note: ")
    note_path = os.path.join(notes_dir, f"{note_name}.md")
    subprocess.run(["nano", str(note_path)])
    print(f"Saved to: {note_path}")
elif start_menu == "2":
    clear_console()
    ascii_title()  

    def main(stdscr):
        
        # --- Configuration ---
        curses.curs_set(0)          # Hide cursor
        stdscr.keypad(True)         # Enable special keys (arrows, enter)
        stdscr.timeout(100)         # Refresh rate (ms) for non-blocking input

        # Sample Data
        notes = sorted(f.name for f in notes_dir.iterdir() if f.is_file())
        current_row = 0
        height, width = stdscr.getmaxyx()

        while True:
            stdscr.clear()
            height, width = stdscr.getmaxyx()

            # 1. Show Notes
            title = "=== My Notes ==="
            stdscr.addstr(0, (width // 2) - (len(title) // 2), title, curses.A_BOLD)
            
            for idx, note in enumerate(notes):
                x = (width // 2) - (len(note) // 2)
                y = idx + 2
                
                # Highlight selected row
                if idx == current_row:
                    stdscr.attron(curses.A_REVERSE)
                    stdscr.addstr(y, x, note)
                    stdscr.attroff(curses.A_REVERSE)
                else:
                    stdscr.addstr(y, x, note)

            stdscr.addstr(height - 1, 0, "UP/DOWN: Navigate | ENTER: Open | D: Delete | R: Rename | Q: Quit")
            stdscr.refresh()

            # 2. Wait for Key Press
            key = stdscr.getch()

            # 3. Handle Input
            if key == curses.KEY_UP and current_row > 0:
                current_row -= 1
                
            elif key == curses.KEY_DOWN and current_row < len(notes) - 1:
                current_row += 1
                
            elif key in [curses.KEY_ENTER, 10, 13]:
                if notes:
                    selected_file = notes[current_row]
                    full_path = os.path.join(notes_dir, selected_file)
                    
                    if os.path.exists(full_path):
                        # 1. Clean up screen before launching nano
                        stdscr.clear()
                        stdscr.refresh()
                        
                        # 2. Launch nano (this suspends curses)
                        subprocess.run(["nano", full_path])
                        
                        # 3. CRITICAL: Restore curses settings immediately after nano exits
                        stdscr.keypad(True)      # Re-enable special keys (Arrows, Enter)
                        curses.curs_set(0)       # Hide cursor again
                        stdscr.timeout(100)      # Restore non-blocking timeout
                        curses.noecho()          # Ensure echo is off
                        
                        # Optional: Clear screen to remove nano's residual output
                        stdscr.clear() 
                    else:
                        stdscr.addstr(height - 2, 0, f"Error: File not found")
                        stdscr.getch()   
                    
            elif key in [ord('d'), ord('D')]:
                # Action: Delete
                if notes:
                    deleted = notes.pop(current_row)
                    if current_row >= len(notes):
                        current_row = max(0, len(notes) - 1)
                    stdscr.addstr(height - 2, 0, f"Deleted: {str(notes_dir) + "/" + str(deleted)} (Press any key)")
                    subprocess.run(["rm", "-rf", str(notes_dir) + "/" + str(deleted)])
                    stdscr.refresh()
                    stdscr.getch()
            elif key in [ord('r'), ord('R')]:
                if notes:
                    # 1. Setup for Input
                    stdscr.timeout(-1) 
                    curses.echo()
                    curses.curs_set(1) 
                
                    stdscr.addstr(height - 2, 0, "New name: " + " " * (width - 10))
                    stdscr.addstr(height - 2, 0, "New name: ")
                    stdscr.refresh()
                
                    # 2. Get Input
                    new_name = stdscr.getstr(height - 2, 11, 50).decode('utf-8', errors='ignore').strip()   
                
                    # 3. Restore Settings
                    curses.noecho()
                    curses.curs_set(0)
                    stdscr.timeout(100)
                    
                    # CRITICAL FIX: Re-enable keypad mode explicitly
                    # This ensures Enter, Arrows, and Delete are read as single constants
                    stdscr.keypad(True) 

                    # 4. Perform Rename
                    if new_name:
                        if not new_name.endswith('.md'):
                            new_name += '.md'
                        
                        src = os.path.join(notes_dir, notes[current_row])
                        dst = os.path.join(notes_dir, new_name)
                        try:
                            os.rename(src, dst)
                            notes[current_row] = new_name
                            msg = f"Renamed to: {new_name}"
                        except Exception as e:
                            msg = f"Error: {str(e)}"
                    
                        stdscr.addstr(height - 2, 0, msg + " " * (width - len(msg)))
                        stdscr.refresh()
                        stdscr.getch()       
                    
            elif key in [ord('q'), ord('Q')]:
                    break

    if __name__ == "__main__":
        curses.wrapper(main)   
elif start_menu == "3":
    exit()
else:
    print("You chose an Unavailable option. please try again.")
    exit()