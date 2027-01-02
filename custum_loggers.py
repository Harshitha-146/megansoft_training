import logging

logging.basicConfig(level=logging.INFO,format="%(name)s-%(levelname)s-%(message)s")


# logger_variable = logging.getLogger("logger_name")
std=logging.getLogger("Student")
teacher_logger=logging.getLogger("Teacher")
fee_logger=logging.getLogger("Fee")

std.info("Student registered successfully")
teacher_logger.info("Teacher attendance updated")
fee_logger.error("Fee payment failed")

# shopping

logger=logging.getLogger("shopping")
logger.setLevel(logging.INFO)

handler=logging.StreamHandler()
formatter=logging.Formatter("%(levelname)s - %(message)s")
handler.setFormatter(formatter)
file_handler=logging.FileHandler("shopping.log")
file_formatter=logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
file_handler.setFormatter(file_formatter)

logger.addHandler(handler)
logger.addHandler(file_handler)

logger.info("Product added")
logger.info("Payment successful")

logger.info("application started")
logger.info("product added to cart")
logger.error("payment failed")
