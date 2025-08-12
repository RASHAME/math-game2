import random

score = 0
level = 1
time_left = 240  # 4 دقائق
target_score = 15
problem = ""
correct_answer = None
status = "ابدأ اللعبة!"
last_result = None

def new_problem():
    global problem, correct_answer, level
    if level < 5:
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
    elif level < 10:
        num1 = random.randint(10, 50)
        num2 = random.randint(10, 50)
    else:
        num1 = random.randint(50, 100)
        num2 = random.randint(50, 100)
    op = random.choice(['+', '-'])
    if op == '+':
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2
    problem = f"المستوى {level}: {num1} {op} {num2} = ؟"
    return problem

def check_answer(ans):
    global score, level, status, last_result
    if ans == correct_answer:
        score += 1
        level += 1
        status = "إجابة صحيحة 🎉"
        last_result = 'correct'
    else:
        status = f"خطأ! الإجابة الصحيحة: {correct_answer}"
        level = max(1, level - 1)
        last_result = 'wrong'

def tick(seconds):
    global time_left, status
    if time_left > 0:
        time_left -= seconds
    if time_left <= 0:
        if score >= target_score:
            status = f"🎉 مبروك! وصلت {score} في 4 دقائق!"
        else:
            status = f"انتهى الوقت! نتيجتك: {score}"

def get_state():
    return {
        "score": score,
        "level": level,
        "time_left": time_left,
        "problem": problem,
        "status": status,
        "last_result": last_result
    }
