import pygame, sys, webbrowser, time, os, random
pygame.init()

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME)
pygame.display.toggle_fullscreen()
pygame.display.set_caption("IndOS 1.2")
icon = pygame.image.load("Logo.png")
pygame.display.set_icon(icon)

font = pygame.font.SysFont(None, 32)
BG_COLOR, TEXT_COLOR = (0, 150, 100), (0, 0, 0)
HOVER_BG, APP_BG = (180, 180, 180), (50, 100, 200)
TASKBAR_COLOR, SEARCH_BORDER = (30, 30, 30), (255, 255, 255)

color_options = [
    ("Green", (0, 150, 100)),
    ("Blue", (50, 100, 200)),
    ("Purple", (100, 0, 150)),
    ("Gray", (80, 80, 80)),
    ("Red", (100, 0, 0))
]
color_buttons = []

taskbar_height, taskbar_y = 60, HEIGHT - 60
search_bar_rect = pygame.Rect(200, taskbar_y + 10, 400, 40)
search_text, active_search, search_results = "", False, []

app_data = [
    ("Command prompt", "CMD.png"),
    ("File explorer", "EXP.png"),
    ("Settings", "SET.png"),
    ("Help", "Logo.png"),
    ("Note Pad", "NOTE.png"),
    ("BlackJack", "JAC.png"),
    ("Calculator", "CALC.png")
]

buttons, cols, icon_size, padding = [], 3, 100, 100
start_x, start_y = 50, 10
for i, (label, img_path) in enumerate(app_data):
    row, col = i // cols, i % cols
    x, y = start_x + col * (icon_size + padding), start_y + row * (icon_size + 60 + padding)
    try: image = pygame.image.load(img_path)
    except: image = pygame.Surface((icon_size, icon_size)); image.fill((200, 200, 200))
    image = pygame.transform.scale(image, (icon_size, icon_size))
    rect = pygame.Rect(x, y, icon_size, icon_size + 40)
    buttons.append((label, image, rect))

back_button = pygame.Rect(50, 50, 120, 50)
current_screen, selected_app = "menu", None
calc_input, calc_result, notepad_text, cmd_output, file_explorer_text = "", "", "", "", ""

blackjack_player, blackjack_dealer = [], []
blackjack_result, blackjack_turn = "", True

def deal_card():
    return random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])

def calculate_score(hand):
    score = sum(hand)
    while score > 21 and 11 in hand:
        hand[hand.index(11)] = 1
        score = sum(hand)
    return score

def start_blackjack():
    global blackjack_player, blackjack_dealer, blackjack_result, blackjack_turn
    blackjack_player = [deal_card(), deal_card()]
    blackjack_dealer = [deal_card(), deal_card()]
    blackjack_result = ""
    blackjack_turn = True

def draw_blackjack():
    win.fill((100, 0, 0))  # Red background
    player_score = calculate_score(blackjack_player)
    dealer_score = calculate_score(blackjack_dealer if not blackjack_turn else [blackjack_dealer[0]])
    win.blit(font.render(f"Your hand: {blackjack_player} (Total: {player_score})", True, (255, 255, 255)), (50, 100))
    win.blit(font.render(f"Dealer shows: {blackjack_dealer[0]}", True, (255, 255, 255)), (50, 150))
    if not blackjack_turn:
        win.blit(font.render(f"Dealer hand: {blackjack_dealer} (Total: {calculate_score(blackjack_dealer)})", True, (255, 255, 0)), (50, 200))
        win.blit(font.render(blackjack_result, True, (255, 0, 0)), (50, 250))
    win.blit(font.render("Press H to Hit, S to Stay", True, (200, 200, 200)), (50, 300))
    draw_back_button()
    draw_taskbar()
    pygame.display.update()

def draw_taskbar():
    # Draw the taskbar background
    pygame.draw.rect(win, TASKBAR_COLOR, (0, taskbar_y, WIDTH, taskbar_height))

    # Draw the search bar border
    pygame.draw.rect(win, SEARCH_BORDER, search_bar_rect, 2)

    # Render the search prompt
    prompt = search_text if search_text else "Search the web..."
    win.blit(font.render(prompt, True, (255, 255, 255)), (search_bar_rect.x + 15, search_bar_rect.y + 5))

    # Render the time on the right side
    time_surface = font.render(time.strftime("%I:%M %p"), True, (255, 255, 255))
    win.blit(time_surface, (WIDTH - time_surface.get_width() - 20, taskbar_y + 15))

    # Load and display the logo image in the bottom-left corner
    logo = pygame.image.load("LOGO.png")
    logo_rect = logo.get_rect()
    logo_rect.bottomleft = (10, HEIGHT - 10)  # Adjust padding as needed
    win.blit(logo, logo_rect)

def draw_back_button():
    color = HOVER_BG if back_button.collidepoint(pygame.mouse.get_pos()) else (255, 255, 255)
    pygame.draw.rect(win, color, back_button)
    win.blit(font.render("Back", True, TEXT_COLOR), (back_button.x + 20, back_button.y + 10))

def draw_menu():
    win.fill(BG_COLOR)
    for label, image, rect in buttons:
        if rect.collidepoint(pygame.mouse.get_pos()): pygame.draw.rect(win, HOVER_BG, rect)
        win.blit(image, (rect.x, rect.y))
        text_surf = font.render(label, True, TEXT_COLOR)
        win.blit(text_surf, (rect.x + (icon_size - text_surf.get_width()) // 2, rect.y + icon_size + 5))
    draw_taskbar(); pygame.display.update()

def draw_search_results():
    win.fill((20, 20, 60))
    for i, (title, url, rect) in enumerate(search_results):
        if rect.collidepoint(pygame.mouse.get_pos()): pygame.draw.rect(win, HOVER_BG, rect)
        win.blit(font.render(title, True, (255, 255, 255)), (rect.x + 10, rect.y + 5))
    draw_back_button(); draw_taskbar(); pygame.display.update()

def perform_search(query):
    global search_results
    raw_results = [("Google", f"https://www.google.com/search?q={query}"),
                   ("DuckDuckGo", f"https://duckduckgo.com/?q={query}"),
                   ("Bing", f"https://www.bing.com/search?q={query}")]
    search_results = [(title, url, pygame.Rect(50, 100 + i * 50, WIDTH - 100, 40)) for i, (title, url) in enumerate(raw_results)]

def draw_calculator():
    win.fill(APP_BG)
    win.blit(font.render(f"Input: {calc_input}", True, (255, 255, 255)), (WIDTH // 2 - 100, HEIGHT // 2 - 40))
    win.blit(font.render(f"Result: {calc_result}", True, (255, 255, 0)), (WIDTH // 2 - 100, HEIGHT // 2))
    draw_back_button(); draw_taskbar(); pygame.display.update()

def draw_notepad():
    win.fill((208, 190, 211))
    note_surface = font.render(f"Note: {notepad_text}", True, (0, 0, 0))
    win.blit(note_surface, (50, HEIGHT // 2))
    draw_back_button(); draw_taskbar(); pygame.display.update()

def draw_cmd():
    win.fill((0, 0, 0))
    prompt = font.render(f"> {cmd_output}", True, (0, 255, 0))
    win.blit(prompt, (50, HEIGHT // 2))
    draw_back_button(); draw_taskbar(); pygame.display.update()

def draw_file_explorer():
    win.fill((56, 56, 56))
    win.blit(font.render("File Explorer", True, (255, 255, 255)), (50, 100))
    lines = file_explorer_text.split("File Explorer\note")
    for i, line in enumerate(lines):
        win.blit(font.render(line, True, (255, 255, 0)), (50, 150 + i * 30))
    draw_back_button(); draw_taskbar(); pygame.display.update()

def draw_settings():
    win.fill(APP_BG)
    win.blit(font.render("Choose Background Color:", True, (255, 255, 255)), (50, 100))
    color_buttons.clear()
    for i, (name, color) in enumerate(color_options):
        rect = pygame.Rect(50, 150 + i * 50, 200, 40)
        pygame.draw.rect(win, color, rect)
        win.blit(font.render(name, True, (255, 255, 255)), (rect.x + 10, rect.y + 5))
        color_buttons.append((rect, color))
    draw_back_button()
    draw_taskbar()
    pygame.display.update()

def draw_generic_app(name):
    win.fill(APP_BG)
    win.blit(font.render(f"You are in {name}", True, (255, 255, 255)), (WIDTH // 2 - 100, HEIGHT // 2))
    draw_back_button()
    draw_taskbar()
    pygame.display.update()

def draw_help():
    win.fill(APP_BG)
    help_box = pygame.Rect(50, 100, WIDTH - 100, 300)
    pygame.draw.rect(win, (240, 240, 240), help_box)
    pygame.draw.rect(win, (0, 0, 0), help_box, 2)
    help_text = font.render("Thank you for choosing IndOS, the search bar is at the bottom of the screen click on an app to use it", True, (0, 0, 0))
    win.blit(help_text, (help_box.x + 10, help_box.y + 10))
    draw_back_button()
    draw_taskbar()
    pygame.display.update()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if search_bar_rect.collidepoint(event.pos):
                active_search = True
            else:
                active_search = False

            if current_screen == "menu":
                for label, _, rect in buttons:
                    if rect.collidepoint(event.pos):
                        selected_app, current_screen = label, label
                        if label == "File explorer":
                            try:
                                with open("FileExplorer/note.txt", "r", encoding="utf-8") as f:
                                    file_explorer_text = f.read()
                            except:
                                file_explorer_text = "No files found."
                        elif label == "BlackJack":
                            start_blackjack()
            elif current_screen in ["Calculator", "Note Pad", "Command prompt", "File explorer", "Settings", "Help", "BlackJack", "search"]:
                if back_button.collidepoint(event.pos):
                    current_screen = "menu"
                if current_screen == "Settings":
                    for rect, color in color_buttons:
                        if rect.collidepoint(event.pos):
                            BG_COLOR = color
                if current_screen == "search":
                    for _, url, rect in search_results:
                        if rect.collidepoint(event.pos):
                            webbrowser.open(url)

        elif event.type == pygame.KEYDOWN:
            if active_search:
                if event.key == pygame.K_RETURN and search_text.strip():
                    perform_search(search_text.strip().replace(" ", "+"))
                    current_screen, active_search, search_text = "search", False, ""
                elif event.key == pygame.K_BACKSPACE:
                    search_text = search_text[:-1]
                else:
                    search_text += event.unicode

            elif current_screen == "Calculator":
                if event.key == pygame.K_RETURN:
                    try:
                        calc_result = str(eval(calc_input))
                    except:
                        calc_result = "Error"
                elif event.key == pygame.K_BACKSPACE:
                    calc_input = calc_input[:-1]
                else:
                    calc_input += event.unicode

            elif current_screen == "Note Pad":
                if event.key == pygame.K_BACKSPACE:
                    notepad_text = notepad_text[:-1]
                elif event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                    try:
                        
                        print("Note saved to FileExplorer/note.txt")
                    except Exception as e:
                        print("Error saving note:", e)
                else:
                    notepad_text += event.unicode

            elif current_screen == "Command prompt":
                if event.key == pygame.K_RETURN:
                    command = cmd_output.strip().lower()
                    if command == "exit":
                        running = False
                    elif command == "help":
                        cmd_output = "Available commands: exit, help, clear"
                    elif command == "clear":
                        cmd_output = ""
                    else:
                        cmd_output = f"Unknown command: {command}"
                elif event.key == pygame.K_BACKSPACE:
                    cmd_output = cmd_output[:-1]
                else:
                    cmd_output += event.unicode

            elif current_screen == "BlackJack":
                if blackjack_turn:
                    if event.key == pygame.K_h:
                        blackjack_player.append(deal_card())
                        if calculate_score(blackjack_player) > 21:
                            blackjack_result = "Bust! You lose."
                            blackjack_turn = False
                    elif event.key == pygame.K_s:
                        while calculate_score(blackjack_dealer) < 17:
                            blackjack_dealer.append(deal_card())
                        player_score = calculate_score(blackjack_player)
                        dealer_score = calculate_score(blackjack_dealer)
                        if dealer_score > 21 or player_score > dealer_score:
                            blackjack_result = "You win!"
                        elif dealer_score == player_score:
                            blackjack_result = "It's a draw."
                        else:
                            blackjack_result = "Dealer wins."
                        blackjack_turn = False
                        

    if current_screen == "menu":
        draw_menu()
    elif current_screen == "Calculator":
        draw_calculator()
    elif current_screen == "Note Pad":
        draw_notepad()
    elif current_screen == "Command prompt":
        draw_cmd()
    elif current_screen == "File explorer":
        draw_file_explorer()
    elif current_screen == "Settings":
        draw_settings()
    elif current_screen == "BlackJack":
        draw_blackjack()
    elif current_screen == "search":
        draw_search_results()
    elif current_screen == "Help":
        draw_help()
    else:
        draw_generic_app(selected_app)

pygame.quit()
sys.exit()
