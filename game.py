from hangman import *


words = load_words()

while has_words(words):
    pair = next_word(words)
    word = get_word(pair)
    hint = get_description(pair)
    board = create_board(word)
    step = start_step()

    show_hint(hint)

    while is_alive(step):
        show_hangman(step)
        show_board(board)
        answer = ask_letter()

        if is_letter(answer):
            if check_letter(word, answer):
                board = open_letter(board, word, answer)
                if is_solved(board):
                    show_board(board)
                    show_win()
                    break
            else:
                step = add_step(step)
        elif check_word(word, answer):
            board = open_all(board, word)
            show_board(board)
            show_win()
            break
        else:
            step = add_step(step)
    else:
        show_hangman(step)
        show_board(board)
        show_lose(word)

    if wants_to_stop():
        break

show_bye()
