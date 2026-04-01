import random
import os

HIDDEN = '■'

STAGES_FOLDER = os.path.join(os.path.dirname(__file__), 'stages')
WORDS_PATH = os.path.join(os.path.dirname(__file__), 'words.txt')


def load_words():
    words = []
    file = open(WORDS_PATH, 'r', encoding='utf-8')
    for line in file:
        line = line.strip()
        if line:
            parts = line.split(':')
            words.append((parts[0].strip(), parts[1].strip()))
    file.close()
    random.shuffle(words)
    return words


def has_words(words):
    return len(words) > 0


def next_word(words):
    return words.pop()


def get_word(word_data):
    return word_data[0]


def get_description(word_data):
    return word_data[1]


def create_board(word):
    return [HIDDEN] * len(word)


def start_step():
    return 0


def add_step(step):
    return step + 1


def is_alive(step):
    total = len(os.listdir(STAGES_FOLDER))
    return step < total - 1


def show_hangman(step):
    path = os.path.join(STAGES_FOLDER, 'stage_' + str(step) + '.txt')
    file = open(path, 'r', encoding='utf-8')
    print(file.read())
    file.close()


def show_board(board):
    print(' '.join(board))


def show_hint(description):
    print('подсказка:', description)


def ask_letter():
    answer = input('введите букву или слово: ').lower().strip()
    while not answer:
        answer = input('попробуйте ещё раз: ').lower().strip()
    return answer


def is_letter(answer):
    return len(answer) == 1


def check_letter(word, letter):
    return letter in word


def open_letter(board, word, letter):
    for i in range(len(word)):
        if word[i] == letter:
            board[i] = letter
    return board


def open_all(board, word):
    for i in range(len(word)):
        board[i] = word[i]
    return board


def is_solved(board):
    return HIDDEN not in board


def check_word(word, answer):
    return word == answer


def show_win():
    print('поздравляю! вы угадали слово!')


def show_lose(word):
    print('вы проиграли! загаданное слово:', word)


def wants_to_stop():
    answer = input('\nхотите сыграть ещё? (да/нет): ').lower().strip()
    return answer != 'да'


def show_bye():
    print('спасибо за игру! до свидания!')
