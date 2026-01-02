import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST=os.getenv("EMAIL_HOST")
EMAIL_PORT=int(os.getenv("EMAIL_PORT"))
EMAIL_USER=os.getenv("EMAIL_USER")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")
recipients=[
    "badugumerina@gmail.com",
    "nareusharani@gmail.com",
    "vishnupriyavshnupriya8554@gmail.com",
    "sireesha2265@gmail.com",
    "bhargavi040106@gmail.com",
    "sruthi072005@gmail.com",
    "narevijay1@gmail.com"
]
message="""Subject: heyyyyyyyyyy
OYYEE,
VINANDI
LECHARA
THINNARA
BAJJUNARA
chaali peting so sleeping
BYE BYE EVERYONE.
REGARDS,
EVARITHE ENDUKU
PADUKONDI INKA"""
server=smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)
for receiver in recipients:
    server.sendmail(
        EMAIL_USER,
        receiver,
        message
    )
    print(f"Email sent successfully to {receiver}")
server.quit()