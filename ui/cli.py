"""Command line interface for the Jarvis-like BMW coding assistant."""

import argparse
from typing import List

from core.assistant import BMWCodingAssistant
from models.vehicle import VehicleProfile


def parse_vehicle_args(args: argparse.Namespace) -> VehicleProfile:
    return VehicleProfile(
        brand=args.brand,
        model=args.model,
        year=args.year,
        vin=args.vin,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Голосовий асистент для кодування BMW з базовим самоосвітнім модулем"
        )
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_vehicle = subparsers.add_parser("add-vehicle", help="Додати новий автомобіль")
    add_vehicle.add_argument("brand")
    add_vehicle.add_argument("model")
    add_vehicle.add_argument("year", type=int)
    add_vehicle.add_argument("vin")

    subparsers.add_parser("list-vehicles", help="Показати зареєстровані авто")
    subparsers.add_parser("update", help="Завантажити знання з інтернету")

    learn = subparsers.add_parser("learn", help="Додати новий голосовий шаблон")
    learn.add_argument("phrase", help="Фраза або команда, яку треба запам'ятати")

    speak = subparsers.add_parser("say", help="Асистент вимовляє повідомлення")
    speak.add_argument("text")

    query = subparsers.add_parser(
        "query", help="Знайти інструкції у базі знань за голосовою командою"
    )
    query.add_argument("text")

    return parser


def interactive_mode(assistant: BMWCodingAssistant) -> int:
    print("Ласкаво просимо до голосового асистента BMW. Доступні команди:")
    print(
        "add <brand> <model> <year> <vin> | list | update | learn <phrase> | "
        "say <text> | query <text> | exit"
    )

    while True:
        try:
            raw = input(">>> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nВихід з асистента.")
            return 0

        if not raw:
            continue

        if raw.lower() in {"exit", "quit"}:
            print("Завершення роботи асистента.")
            return 0

        parts = raw.split()
        command, *args = parts

        if command == "add":
            if len(args) != 4:
                print("Формат: add <brand> <model> <year> <vin>")
                continue
            brand, model, year_str, vin = args
            if not year_str.isdigit():
                print("Рік має бути числом")
                continue
            profile = VehicleProfile(
                brand=brand, model=model, year=int(year_str), vin=vin
            )
            assistant.register_vehicle(profile)
            assistant.speak(f"Додано {profile}")
            continue

        if command == "list":
            vehicles = assistant.list_vehicles()
            for vehicle in vehicles:
                print(vehicle)
            if not vehicles:
                print("Немає доданих автомобілів.")
            continue

        if command == "update":
            updates = assistant.download_remote_updates()
            assistant.speak(f"Отримано {len(updates)} оновлень")
            continue

        if command == "learn":
            if not args:
                print("Вкажіть фразу: learn <phrase>")
                continue
            phrase = " ".join(args)
            new_entry = assistant.learn_from_feedback(phrase)
            assistant.speak(f"Збережено команду: {new_entry}")
            continue

        if command == "say":
            if not args:
                print("Вкажіть текст для озвучення")
                continue
            assistant.speak(" ".join(args))
            continue

        if command == "query":
            if not args:
                print("Вкажіть текст для пошуку")
                continue
            result = assistant.process_voice_command(" ".join(args))
            assistant.speak(result.message)
            if not result.success:
                print("Команду не знайдено у базі знань.")
            continue

        print(
            "Невідома команда. Використайте add, list, update, learn, say, query або exit."
        )

    return 0


def run_cli(argv: List[str]) -> int:
    assistant = BMWCodingAssistant()

    if not argv:
        return interactive_mode(assistant)

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add-vehicle":
        profile = parse_vehicle_args(args)
        assistant.register_vehicle(profile)
        assistant.speak(f"Додано {profile}")
        return 0

    if args.command == "list-vehicles":
        vehicles = assistant.list_vehicles()
        for vehicle in vehicles:
            print(vehicle)
        if not vehicles:
            print("Немає доданих автомобілів.")
        return 0

    if args.command == "update":
        updates = assistant.download_remote_updates()
        assistant.speak(f"Отримано {len(updates)} оновлень")
        return 0

    if args.command == "learn":
        new_entry = assistant.learn_from_feedback(args.phrase)
        assistant.speak(f"Збережено команду: {new_entry}")
        return 0

    if args.command == "say":
        assistant.speak(args.text)
        return 0

    if args.command == "query":
        result = assistant.process_voice_command(args.text)
        assistant.speak(result.message)
        if not result.success:
            return 1
        return 0

    return 1


if __name__ == "__main__":
    import sys

    raise SystemExit(run_cli(sys.argv[1:]))

