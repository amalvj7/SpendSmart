import logging


def set_up_log(name , file_name):

    logger  = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    file_handler  = logging.FileHandler(file_name)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger
