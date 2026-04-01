import pygame
import chess
import chess.pgn
import os

WIDTH, HEIGHT = 800, 800
SQUARE_SIZE = WIDTH // 8
ASSETS_PATH = "assets"
FPS = 5 

def load_images():
    images = {}
    pieces_map = {'p': 'pesh', 'r': 'Bash', 'n': 'Kon', 'b': 'Slon', 'q': 'Kwin', 'k': 'King'}
    for color in ['w', 'b']:
        for key, filename in pieces_map.items():
            path = os.path.join(ASSETS_PATH, f"{filename}.png")
            if os.path.exists(path):
                img = pygame.image.load(path).convert_alpha()
                img = pygame.transform.scale(img, (SQUARE_SIZE, SQUARE_SIZE))
                if color == 'b':
                    ov = pygame.Surface(img.get_size()); ov.fill((80,80,80))
                    img.blit(ov, (0,0), special_flags=pygame.BLEND_RGB_SUB)
                images[color + key] = img
    return images

def draw_board(win, board, images):
    for r in range(8):
        for c in range(8):
            color = (240, 217, 181) if (r+c)%2==0 else (181, 136, 99)
            pygame.draw.rect(win, color, (c*SQUARE_SIZE, r*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
    
    piece_symbols = {'P':'wp','N':'wn','B':'wb','R':'wr','Q':'wq','K':'wk','p':'bp','n':'bn','b':'bb','r':'br','q':'bq','k':'bk'}
    for sq in chess.SQUARES:
        p = board.piece_at(sq)
        if p:
            img = images.get(piece_symbols[p.symbol()])
            if img: win.blit(img, (chess.square_file(sq)*SQUARE_SIZE, (7-chess.square_rank(sq))*SQUARE_SIZE))

if __name__ == '__main__':
    pygame.init()
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    IMAGES = load_images()
    CLOCK = pygame.time.Clock()
    
    pgn_path = "multi_games.pgn"
    if not os.path.exists(pgn_path):
        print("!!! ОШИБКА: Файл multi_games.pgn не найден. Сначала запусти player.py"); pygame.quit(); exit()

    print("="*40)
    print("ЗАПУСК КИНОТЕАТРА: ПОКАЗ 10 ИГР")
    print("="*40)

    with open(pgn_path) as f:
        game_idx = 1
        while True:
            game = chess.pgn.read_game(f)
            if not game: break
            
            board = game.board()
            moves = list(game.mainline_moves())
            
            temp_board = chess.Board()
            for m in moves:
                temp_board.push(m)
            
            actual_result = temp_board.result() 
            if actual_result == "1-0":
                winner_text = "ПОБЕДА БЕЛЫХ (Ваш AI)"
            elif actual_result == "0-1":
                winner_text = "ПОБЕДА ЧЕРНЫХ (Stockfish)"
            else:
                winner_text = "НИЧЬЯ"

            print(f"\n--- ВОСПРОИЗВЕДЕНИЕ ИГРЫ №{game_idx} ---")
            print(f"Прогноз исхода: {winner_text} ({actual_result})")
            
            for move in moves:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT: pygame.quit(); exit()
                
                board.push(move)
                pygame.display.set_caption(f"Игра {game_idx}/10 | Итог: {actual_result} | Ход: {move}")
                
                draw_board(WIN, board, IMAGES)
                pygame.display.update()
                CLOCK.tick(FPS)
            
            print(f"Игра №{game_idx} завершена. Финальный счет: {actual_result}")
            pygame.time.delay(2000) 
            game_idx += 1

    print("\n" + "="*40)
    print("ПРОСМОТР ВСЕХ ИГР ЗАВЕРШЕН")
    print("="*40)
    pygame.quit()
    # MADE BY GEMINI