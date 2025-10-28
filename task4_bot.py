"""
Task 4: Console assistant bot (CLI)
Enhanced with @input_error decorator for exception handling.

Commands (case-insensitive):
  - hello -> prints 'How can I help you?'
  - add <name> <phone> -> add a contact
  - change <name> <new_phone> -> update contact
  - phone <name> -> show phone
  - all -> list all contacts
  - close | exit -> quit
"""

from __future__ import annotations
from typing import Dict, Tuple, Callable

Contacts = Dict[str, str]


def input_error(func: Callable) -> Callable:
    """Decorator for handling user input errors gracefully."""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Contact not found."
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter user name."
    return inner


def parse_input(user_input: str) -> Tuple[str, ...]:
    if not user_input.strip():
        return ("",)
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return (cmd, *args)


@input_error
def add_contact(args: list[str], contacts: Contacts) -> str:
    name, phone = args  # ValueError/IndexError if wrong args count
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list[str], contacts: Contacts) -> str:
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: list[str], contacts: Contacts) -> str:
    (name,) = args
    if name not in contacts:
        raise KeyError
    return contacts[name]


def show_all(contacts: Contacts) -> str:
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    contacts: Contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        parsed = list(parse_input(user_input))
        if not parsed or parsed[0] == "":
            print("Invalid command.")
            continue

        command, *args = parsed

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
