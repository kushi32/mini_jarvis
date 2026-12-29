"""Mini Jarvis entry point: listen, parse, act, log, repeat."""

from actions import run
from intents import parse
from measure import load_log, log_command, report
from voice import listen


def main():
    print("Mini Jarvis. Speak a command, type report for stats, quit to exit.")
    while True:
        command = listen()
        text = command.strip().lower()
        if text in {"quit", "exit"}:
            print("Bye.")
            break
        if text == "report":
            print(report(load_log()))
            continue
        intent = parse(command)["intent"]
        print(run(intent))
        answer = input("Was that right? y/n: ").strip().lower()
        log_command(command, intent, answer == "y")


if __name__ == "__main__":
    main()
