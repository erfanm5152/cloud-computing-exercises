import pika
import requests
from django.conf import settings
from django.db import connection


def face_detection(image_url):
    api_key = 'REDACTED_COURSEWORK_SECRET'
    api_secret = 'REDACTED_COURSEWORK_SECRET'

    response = requests.get(
        'https://api.imagga.com/v2/faces/detections?image_url=%s&return_face_id=1' % (image_url.split('?')[0]),
        auth=(api_key, api_secret))  # bedone split javab nemide

    if not response.json()['result']['faces']:
        return False, None
    else:
        return True, response.json()['result']['faces'][0]['face_id']


def face_similarity(face1_id, face2_id):
    api_key = 'REDACTED_COURSEWORK_SECRET'
    api_secret = 'REDACTED_COURSEWORK_SECRET'

    response = requests.get(
        'https://api.imagga.com/v2/faces/similarity?face_id=%s&second_face_id=%s' % (face1_id, face2_id),
        auth=(api_key, api_secret))

    return response.json()['result']['score']


def send_email_message(message, email):
    requests.post("https://api.mailgun.net/v3/example.invalid/messages",
                  auth=("api", "REDACTED_COURSEWORK_SECRET"),
                  data={"from": "notifications@example.invalid",
                        "to": [f'{email}'],
                        "subject": "Authentication",
                        "text": f'{message}'})


def callback(ch, method, properties, body):
    cursor = connection.cursor()
    try:
        cursor.execute(f"SELECT image1,image2,email FROM api_user WHERE id={int(body)}")
        image1_url, image2_url, email = cursor.fetchone()
        connection.commit()
    except Exception as error:
        print("Error1:", error)

    face1_detect, face_id1 = face_detection(image1_url)
    face2_detect, face_id2 = face_detection(image2_url)
    if face1_detect and face2_detect:
        if face_similarity(face_id1, face_id2) >= 80:
            # cursor = connection.cursor()
            try:
                cursor.execute(f"UPDATE api_user SET state='pass' WHERE id={int(body)}")
                connection.commit()
            except Exception as error:
                print("Error2:", error)
            send_email_message('Your authentication has been confirmed.', email)
        send_email_message('Your authentication was rejected.', email)
    else:
        # cursor = connection.cursor()
        try:
            cursor.execute(f"UPDATE api_user SET state='rejected' WHERE id={int(body)}")
            connection.commit()
        except Exception as error:
            print("Error3:", error)
        send_email_message('Your authentication was rejected.', email)


def consume():
    connection = pika.BlockingConnection(pika.URLParameters(settings.RABBITMQ_URL))
    channel = connection.channel()
    channel.queue_declare(queue='mq')
    channel.basic_consume(queue='mq', on_message_callback=callback, auto_ack=True)
    channel.start_consuming()
