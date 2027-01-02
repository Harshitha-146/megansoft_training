import logging
# # logging.basicConfig( filename="practice.log",
# #     level=logging.INFO,
# #     format="%(levelname)s - %(message)s"
# # )
# # product="laptop"
# # price=50000
# # logging.info(f"product {product} costs {price}")



# # banking system


# # logging.basicConfig(
# #     filename="banking.log",
# #     level=logging.INFO,
# #     format="%(levelname)s - %(message)s"
# # )
# # customer = "Harshitha"
# # balance = 10000
# # deposite=2000

# # logging.info("Bank application started")
# # logging.info(f"Customer {customer} and {balance}")
# # logging.info(f"Money deposited:{deposite}")
# # logging.info(f"Updated balance:{balance+deposite}")


# # logs with exception
# logging.basicConfig(filename="division.log",
#                     level=logging.ERROR
#                     )
# a=20
# b=0
# try:
#     print(a/b)
# except ZeroDivisionError:
#     logging.exception("can't divide with zero")


logging.basicConfig(level=logging.ERROR)
balance=5000
withdraw=7000
try:
    if withdraw>balance:
        raise ValueError("insufficient balance")
except ValueError:
    logging.exception("Withdrawal failed")