"""Mini Jarvis entry point: listen, parse, act, repeat."""

from actions import run
from intents import parse
from voice import listen


def main():
    print("Mini Jarvis. Press Enter to speak, or type quit to exit.")
    while True:
        command = listen()
        if command.strip().lower() in {"quit", "exit"}:
            print("Bye.")
            break
        intent = parse(command)["intent"]
        print(run(intent))


if __name__ == "__main__":
    main()
