
from core.brain import AlexBrain
from memory.database import AlexMemory


def main():
    brain = AlexBrain()
    memory = AlexMemory()

    print("\n================================")
    print("          ALEX AI v0.1")
    print("     YOUR OWN INTELLIGENCE")
    print("================================")
    print("Ekri 'exit' pou soti.")
    print("Ekri 'history' pou wè konvèsasyon.")
    print("--------------------------------")

    while True:
        try:
            message = input("\nOU > ").strip()

            if message.lower() in ("exit", "quit", "soti"):
                print("\nALEX AI > Orevwa! N a wè pita.")
                break

            if message.lower() == "history":
                conversations = memory.history()

                print("\n--- ISTORIK ---")

                for user, answer, date in reversed(conversations):
                    print(f"\nOU: {user}")
                    print(f"ALEX: {answer}")
                    print(f"DAT: {date}")

                if not conversations:
                    print("Pa gen konvèsasyon ankò.")

                continue

            response = brain.think(message)

            print(f"\nALEX AI > {response}")

            memory.save(message, response)

        except KeyboardInterrupt:
            print("\nALEX AI ap fèmen.")
            break

        except Exception as error:
            print(f"Erè: {error}")

    memory.close()


if __name__ == "__main__":
    main()

