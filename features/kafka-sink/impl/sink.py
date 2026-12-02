"""Kafka sink skeleton."""


def publish(producer, topic, rows):
    for row in rows:
        producer.send(topic, value=row)
