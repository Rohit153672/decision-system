import random
import time


def fraud_check():

    time.sleep(1)

    if random.random() < 0.3:
        raise Exception("Fraud service unavailable")

    return True