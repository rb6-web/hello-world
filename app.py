# app.py
# برنامج بسيط لحساب مجموع رقمين

def add_numbers(a, b):
    return a + b

if __name__ == "__main__":
    print("مرحبًا بك في برنامج الجمع!")
    x = float(input("أدخل الرقم الأول: "))
    y = float(input("أدخل الرقم الثاني: "))
    print(f"المجموع هو: {add_numbers(x, y)}")
