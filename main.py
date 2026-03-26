from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
        QApplication, QWidget, 
        QHBoxLayout, QVBoxLayout, 
        QGroupBox, QButtonGroup, QRadioButton,  
        QPushButton, QLabel)
from random import *

class Question:
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

questions_list = []
questions_list.append(Question('На каком языке говорят в Австрии?', 'Немецкий', 'Английский', 'Голландский', 'Португальский'))
questions_list.append(Question('Какая столица Бельгии?', 'Брюссель', 'Амстердам', 'Париж', 'Рим'))
questions_list.append(Question('Самый продаваемый телефон в мире?', 'Айфон', 'Самсунг', 'Хуавей', 'Хонор'))
questions_list.append(Question('Чемпион полусреднего веса в UFC', 'Ислам Махачев', 'Александер Волкановски', 'Илья Топурия', 'Джон Джонс'))
questions_list.append(Question('Где живет лев?', 'В Африке', 'В Европе', 'В Северной Америке', 'В Австралии'))

app = QApplication([])

window = QWidget()
window.setWindowTitle('MemoryCard')

question = QLabel('Какой национальности не существует?')
answer = QPushButton('Ответить')

RadioGroupBox = QGroupBox('Варианты ответов')
btn1 = QRadioButton('Энцы')
btn2 = QRadioButton('Чулымцы')
btn3 = QRadioButton('Смурфы')
btn4 = QRadioButton('Алеуты')

RadioGroup = QButtonGroup()
RadioGroup.addButton(btn1)
RadioGroup.addButton(btn2)
RadioGroup.addButton(btn3)
RadioGroup.addButton(btn4)

Layout1 = QVBoxLayout()
Layout2 = QHBoxLayout()
Layout3 = QHBoxLayout()

Layout2.addWidget(btn1, alignment= Qt.AlignCenter)
Layout2.addWidget(btn2, alignment= Qt.AlignCenter)
Layout3.addWidget(btn3, alignment= Qt.AlignCenter)
Layout3.addWidget(btn4, alignment= Qt.AlignCenter)

Layout1.addLayout(Layout2)
Layout1.addLayout(Layout3)

RadioGroupBox.setLayout(Layout1)

main_win_layout1 = QHBoxLayout()  #Layout для вопроса 
main_win_layout2 = QHBoxLayout()  #Layout для RadioGroupbox
main_win_layout3 = QHBoxLayout()  #Layout для кнопки ответить

main_win_layout1.addWidget(question, alignment=(Qt.AlignHCenter | Qt.AlignTop))
main_win_layout2.addWidget(RadioGroupBox)


AnswerGroupBox = QGroupBox('Результат теста')
answer1 = QLabel('Правильно/Неправильно')
answer2 = QLabel('Правильный ответ')

Answer_layout = QVBoxLayout()
Answer_layout.addWidget(answer1, alignment= (Qt.AlignLeft | Qt.AlignTop))
Answer_layout.addWidget(answer2, alignment= Qt.AlignCenter)

AnswerGroupBox.setLayout(Answer_layout)

main_win_layout2.addWidget(AnswerGroupBox)
AnswerGroupBox.hide()
main_win_layout3.addStretch(1)
main_win_layout3.addWidget(answer, alignment=(Qt.AlignHCenter | Qt.AlignVCenter), stretch = 2)
main_win_layout3.addStretch(1)
main_layout = QVBoxLayout()

main_layout.addLayout(main_win_layout1, stretch = 2)#добавить к главному лэйауту лэйауты на 33,34,35 строке 
main_layout.addLayout(main_win_layout2, stretch = 8)
main_layout.addStretch(1)
main_layout.addLayout(main_win_layout3, stretch = 1)
main_layout.addStretch(1)
main_layout.setSpacing(5)


def show_result():
    RadioGroupBox.hide()
    AnswerGroupBox.show()
    answer.setText('Следующий вопрос')

def show_question():
    AnswerGroupBox.hide()
    RadioGroupBox.show()
    answer.setText('Ответить')
    RadioGroup.setExclusive(False)
    btn1.setChecked(False)
    btn2.setChecked(False)
    btn3.setChecked(False)
    btn4.setChecked(False)
    RadioGroup.setExclusive(True)

def start_test():
    if answer.text() == 'Ответить':
        show_result()
    elif answer.text() == 'Следующий вопрос':
        show_question()

answers = [btn1, btn2, btn3, btn4]

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    question.setText(q.question)
    answer2.setText(q.right_answer)
    show_question()

def show_correct(res):
    answer1.setText(res)
    show_result()


def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно!')
        window.right_answers += 1
        print(f'Статистика\n-Всего вопросов: {window.right_answers}\n-Правильных ответов: {window.answers}')
        print('Рейтинг:' + str(window.right_answers/window.answers*100) + '%')
    else:
        show_correct('Неправильно!')
        print('Рейтинг:' + str(window.answers/window.right_answers*100) + '%')

def next_question():
    cur_question = randint(0, len(questions_list) - 1)
    q = questions_list[cur_question]
    ask(q)
    window.answers += 1
    print('Рейтинг:' + str(window.answers/window.right_answers*100) + '%')
    print(f'Статистика\n-Всего вопросов: {window.right_answers}\n-Правильных ответов: {window.answers}')

def click_OK():
    if answer.text() == 'Ответить':
        check_answer()
    elif answer.text() == 'Следующий вопрос':
        next_question() 


q = Question('Какой национальности не существует?', 'Смурфы', 'Буряты', 'Калмыки', 'Якуты')
ask(q)


answer.clicked.connect(click_OK)

window.right_answers = 1
window.answers = 1

window.setLayout(main_layout)
window.show()
app.exec_()










