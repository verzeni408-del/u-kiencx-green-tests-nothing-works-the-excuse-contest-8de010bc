import os

bits = (
    "I mocked the clock to noon for the tests; ",
    "in production it was 2am, the cleanup cron ran, ",
    "and it deleted yesterday's paid orders.",
)

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write("".join(bits))
