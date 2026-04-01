import chess
import chess.engine
import chess.pgn
import multiprocessing
import os

PST = {
    chess.PAWN: [0,0,0,0,0,0,0,0, 50,50,50,50,50,50,50,50, 10,10,20,30,30,20,10,10, 5,5,10,25,25,10,5,5, 0,0,0,20,20,0,0,0, 5,-5,-10,0,0,-10,-5,5, 5,10,10,-20,-20,10,10,5, 0,0,0,0,0,0,0,0],
    chess.KNIGHT: [-50,-40,-30,-30,-30,-30,-40,-50, -40,-20,0,0,0,0,-20,-40, -30,0,10,15,15,10,0,-30, -30,5,15,20,20,15,5,-30, -30,0,15,20,20,15,0,-30, -30,5,10,15,15,10,5,-30, -40,-20,0,5,5,0,-20,-40, -50,-40,-30,-30,-30,-30,-40,-50],
    chess.BISHOP: [-20,-10,-10,-10,-10,-10,-10,-20, -10,0,0,0,0,0,0,-10, -10,0,5,10,10,5,0,-10, -10,5,5,10,10,5,5,-10, -10,0,10,10,10,10,0,-10, -10,10,10,10,10,10,10,-10, -10,5,0,0,0,0,5,-10, -20,-10,-10,-10,-10,-10,-10,-20],
    chess.ROOK: [0,0,0,0,0,0,0,0, 5,10,10,10,10,10,10,5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, -5,0,0,0,0,0,0,-5, 0,0,0,5,5,0,0,0],
    chess.QUEEN: [-20,-10,-10,-5,-5,-10,-10,-20, -10,0,0,0,0,0,0,-10, -10,0,5,5,5,5,0,-10, -5,0,5,5,5,5,0,-5, 0,0,5,5,5,5,0,-5, -10,5,5,5,5,5,0,-10, -10,0,5,0,0,0,0,-10, -20,-10,-10,-5,-5,-10,-10,-20],
    chess.KING: [-30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -30,-40,-40,-50,-50,-40,-40,-30, -20,-30,-30,-40,-40,-30,-30,-20, -10,-20,-20,-20,-20,-20,-20,-10, 20,20,0,0,0,0,20,20, 20,30,10,0,0,10,30,20]
}

def evaluate_board(board):
    if board.is_checkmate(): return -99999 if board.turn else 99999
    if board.is_stalemate() or board.is_insufficient_material(): return 0
    values = {chess.PAWN: 100, chess.KNIGHT: 320, chess.BISHOP: 330, chess.ROOK: 500, chess.QUEEN: 900, chess.KING: 20000}
    score = 0
    for sq in chess.SQUARES:
        piece = board.piece_at(sq)
        if piece:
            val = values[piece.piece_type]
            idx = sq if piece.color == chess.WHITE else chess.square_mirror(sq)
            pst_val = PST[piece.piece_type][idx]
            if piece.color == chess.WHITE: score += (val + pst_val)
            else: score -= (val + pst_val)
    return score

def quiesce(board, alpha, beta):
    stand_pat = evaluate_board(board)
    if stand_pat >= beta: return beta
    if alpha < stand_pat: alpha = stand_pat
    for move in board.legal_moves:
        if board.is_capture(move):
            board.push(move); score = -quiesce(board, -beta, -alpha); board.pop()
            if score >= beta: return beta
            if score > alpha: alpha = score
    return alpha

def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0: return quiesce(board, alpha, beta)
    moves = sorted(board.legal_moves, key=lambda m: board.is_capture(m), reverse=True)
    if maximizing:
        max_eval = -float('inf')
        for move in moves:
            board.push(move); eval = minimax(board, depth-1, alpha, beta, False); board.pop()
            max_eval = max(max_eval, eval); alpha = max(alpha, eval)
            if beta <= alpha: break
        return max_eval
    else:
        min_eval = float('inf')
        for move in moves:
            board.push(move); eval = minimax(board, depth-1, alpha, beta, True); board.pop()
            min_eval = min(min_eval, eval); beta = min(beta, eval)
            if beta <= alpha: break
        return min_eval

def parallel_task(args):
    move_uci, fen, depth = args
    temp_board = chess.Board(fen)
    move = chess.Move.from_uci(move_uci)
    temp_board.push(move)
    val = minimax(temp_board, depth - 1, -float('inf'), float('inf'), False)
    return val, move_uci

def get_best_move_parallel(board, pool):
    depth = 3
    tasks = [(move.uci(), board.fen(), depth) for move in board.legal_moves]
    if not tasks: return None
    results = pool.map(parallel_task, tasks)
    best_move_uci = max(results, key=lambda x: x[0])[1]
    return chess.Move.from_uci(best_move_uci)

if __name__ == '__main__':
    multiprocessing.freeze_support()
    STOCKFISH_PATH = r"G:\Rabota\Video\Video2\Code\stockfish\stockfish-windows-x86-64-avx2.exe"
    
    try:
        engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)
    except Exception as e:
        print(f"!!! ОШИБКА: Не удалось запустить Stockfish. Проверь путь: {e}"); exit()

    pool = multiprocessing.Pool(processes=multiprocessing.cpu_count())
    output_file = "multi_games.pgn"
    
    if os.path.exists(output_file): os.remove(output_file)

    print("="*40)
    print("НАЧИНАЕМ ГЕНЕРАЦИЮ 10 ШАХМАТНЫХ БИТВ")
    print("Белые: Твой AI алгоритм | Черные: Stockfish")
    print("="*40)

    for i in range(1, 11):
        print(f"\n>>> ПАРТИЯ №{i} ЗАПУЩЕНА")
        board = chess.Board()
        game_log = chess.pgn.Game()
        game_log.headers["Event"] = f"AI Battle Game {i}"
        node = game_log

        while not board.is_game_over():
            move_num = board.fullmove_number
            if board.turn == chess.WHITE:
                move = get_best_move_parallel(board, pool)
                side = "Белые (AI)"
            else:
                result = engine.play(board, chess.engine.Limit(time=0.05))
                move = result.move
                side = "Черные (Stockfish)"
            
            if move:
                print(f"  Ход {move_num}: {side} -> {move}")
                board.push(move)
                node = node.add_main_variation(move)
            else: 
                break
        
        with open(output_file, "a") as f:
            f.write(str(game_log) + "\n\n")
        
        res = board.result()
        print(f"--- ПАРТИЯ №{i} ОКОНЧЕНА. РЕЗУЛЬТАТ: {res} ---")

    pool.close(); pool.join(); engine.quit()
    print("\n" + "="*40)
    print(f"ГОТОВО! Все 10 игр сохранены в {output_file}")
    print("="*40)
    # MADE BY GEMINI
    # Честно, я ебал в жопу всю эту хуйню писать.
    # Не горжусь, что я использую ИИ для создания кода, но ладно.
    # Основные программы писал сам (хотя с понятиями нейросетей мне помог ChatGPT)
    # Писать нейросети очень сложно(кто-бы мог подумать), так что вот так. Грустно :(