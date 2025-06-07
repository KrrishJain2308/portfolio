import smtplib, ssl


def send_email(message):
    host =  "smtp.gmail.com"
    port = 465


    username = "krrishjain.2308@gmail.com"
    password = "letz sxxw euyq jjqo"

    receiver = "krrishjain.2308@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context= context) as server:
        server.login(username, password)
        server.sendmail(username, receiver,message)