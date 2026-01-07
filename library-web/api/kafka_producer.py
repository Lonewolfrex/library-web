from kafka import KafkaProducer
import json
import os
from django.conf import settings

# KRaft mode - single broker
producer = KafkaProducer(
    bootstrap_servers=os.getenv('KAFKA_BROKER', 'kafka:9092'),
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

def send_transaction_event(event_type, transaction_data):
    """Send transaction events to Kafka topic"""
    message = {
        'event_type': event_type,
        'transaction_id': transaction_data.get('id'),
        'user_id': transaction_data.get('user'),
        'book_isbn': transaction_data.get('book'),
        'timestamp': transaction_data.get('timestamp')
    }
    producer.send(event_type, message)
    producer.flush()
