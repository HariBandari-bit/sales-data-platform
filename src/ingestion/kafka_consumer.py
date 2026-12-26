"""Kafka consumer example. In real job: read events, land raw bronze, commit offset only after safe load."""
# from kafka import KafkaConsumer
# consumer = KafkaConsumer("orders", bootstrap_servers="localhost:9092", group_id="sales-platform")
# for msg in consumer: save_raw(msg.value); consumer.commit()
print("Kafka consumer template: subscribe -> save raw -> commit offset after load")
