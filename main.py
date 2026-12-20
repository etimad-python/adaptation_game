from turtle import Screen
from animal import Animal
from scoreboard import Scoreboard
window=Screen()
window.bgcolor('white')
window.title('adaptation_game ')
window.setup(width=600,height=600)
player=Animal()
scoreboard=Scoreboard()
questions=[
    {
        'env':'the desert',
        'q':'ما التكيف المناسب لثعلب الفنك ',
        'choose':'أ-أذن طويلة ب-فراء أبيض ج-أرجل خلفية طويلة',
        'answer':'أ' ,
        'bg_color':'yellow'      
    },
    {
        'env':'البيئة القطبية الباردة(الدب القطبي)',
        'q':'كيف يختفي الدب القطبي بين الثلوج لصيد فرائسه',
        'choose':'أ-اللهث مثل الكلاب ب-الألوان الزاهية ج-الفراء الأبيض الكثيف',
        'answer':'ج',
        'bg_color':'white'
    },
    {
        'env':'الغابات المطيرة(حرباء النمر)',
        'q':'كيف تخمي حرباء النمر نفسها من الأعداء؟',
        'choose':'أ-الحفر في الرمال ب-نفخ جسمها بالهواءوتغيير شكلها ج-الهجرة شتاءً',
        'answer':'ب',
        'bg_color':'green'
    },
    {
        'env':'الصحراء(اليربوع)',
        'q':'ما التكيف الذي يجعل هروب اليربوع من أعداءه سريعاً؟',
        'choose':'أ-أقدامه الأمامية طويلةب- أقدامه الخلفية طويلة ج- أذناه طويلة',
        'answer':'ب',
        'bg_color':'yellow'
    },
]

for item in questions:
    window.bgcolor(item['bg_color'])
    full_question=f'{item['env']}\n{item['q']}\n{item['choose']}'
    user_answer=window.textinput(title='تحدي التكبف والبقاء',prompt=full_question)
    if user_answer==item['answer']:
        player.move()
        scoreboard.increase_score()
scoreboard.game_over(len(questions))




window.exitonclick()