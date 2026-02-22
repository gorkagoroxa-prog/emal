import os
from dotenv import load_dotenv
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def main():
    load_dotenv()
    password= os.getenv("PASSWORD")
    email= os.getenv("EMAIL")
    server = smtplib.SMTP_SSL('smtp.yandex.ru:465')
    msg = MIMEMultipart()
    msg["From"] = email
    msg["To"] = email
    msg["Subject"] = "Важная информация! "
    coplited_modules=["Python введение","Python введение.продолжение","2D игры на construct 3"]
    processed_modules=["мобильная разроботка в Thunkable","Api веб-сервисов","Github","Командная строка"]
    time="2 года"
    text=f"Привет Мама, я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {coplited_modules}! Сейчас я работаю над модулями {processed_modules}. Обучение мне нравится, я получил море знаний!"
    if not coplited_modules:
        text=f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями нет . Пока что я улучшаю свои навыки и узнаю много нового!"
    msg.attach(MIMEText(text, "plain"))
    server.login(msg["From"], password)
    server.sendmail(msg["From"], msg["To"],msg.as_string())
    server.quit()


if __name__ == "__main__":
    main()