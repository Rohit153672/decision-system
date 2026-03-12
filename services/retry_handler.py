def retry_operation(func, retries=3):

    for attempt in range(retries):

        try:

            return func()

        except Exception:

            if attempt == retries - 1:
                raise