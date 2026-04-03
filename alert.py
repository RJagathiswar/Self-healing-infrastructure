import smtplib

def send_email_alert(message):
    sender_email = "devas.raji@gmail.com"
    receiver_email = "jagathish.rajendran@gmail.com"
    password = "rcafkctuxyunpaba"

   
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)

        subject = "System Alert"
        email_message = subject + "\n\n" + message

        server.sendmail(sender_email, receiver_email, email_message)
        server.quit()
        print("Email sent successfully")

    except Exception as e:
        print("Email failed:", e)
