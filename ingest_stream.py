from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'cognify_topic',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    group_id='cognify_consumer'
)

for msg in consumer:
    payload = json.loads(msg.value.decode('utf-8'))
    # write to raw storage or call extractor
    print('Received', payload.get('id'))
