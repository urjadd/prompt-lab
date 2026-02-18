import argparse
from prompt_lab.model import ModelConfig, get_model


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prompt_lab",
        description="Prompt Lab: prompt runner + validators + temperature sweeps.",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    run_p = sub.add_parser("run", help="Run a single prompt (mock for now)")
    run_p.add_argument("--prompt", default="prompts/hello.txt", help="Path to the prompt file")
    run_p.add_argument("--temperature", type=float, default=0.7, help="Sampling temperature")

    sweep_p = sub.add_parser("sweep", help="Run a temperature sweep (placeholder)")
    sweep_p.add_argument("--prompt", default="prompts/hello.txt", help="Path to prompt file")
    sweep_p.add_argument("--temps", default="0.0,0.3,0.7,1.0", help="Comma-separated temperatures")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        with open(args.prompt, "r", encoding="utf-8") as f:
            prompt_text = f.read()

        cfg = ModelConfig(temperature=args.temperature)
        model = get_model(cfg)

        response = model.generate(prompt_text, cfg)
        print(response)
        return 0

    if args.command == "sweep":

        with open(args.prompt, 'r', encoding = 'utf - 8') as f:
            prompt_text = f.read()

        temps = [t.strip() for t in args.temps.split(",") if t.strip()]

        for t in temps:
            cfg = ModelConfig(temperature = t)
            model = get_model(cfg)
            response = model.generate(prompt_text, cfg)

            print("=" * 60)
            print(f"TEMPERATURE = {t}")
            print(response)

        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
