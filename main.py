import argparse

from boot.animation import boot
from terminal.interface import run

def main():
    parser = argparse.ArgumentParser(
        description="NOVA Technology Platform"
    )

    parser.add_argument(
        "--no-animation",
        action="store_true",
        help="Skip startup animation"
    )

    args = parser.parse_args()

    if not args.no_animation:
        boot()

    run()

if __name__ == "__main__":
    main()
