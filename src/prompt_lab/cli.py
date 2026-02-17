import argparse

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='prompt_lab',
        description="Prompt Lab: prompt runner + validators + temperature sweeps."
    )

    sub = parser.add_subparsers(dest = 'command', required = True)

    run_p = sub.add_parser("run", help = "Run a single prompt (placeholder)")
    run_p.add_argument("--prompt", default = 'prompt/hello.txt', help='path to the prompt file')
    run_p.add_argument("--temperature", type = float, default = 0.7, help="Sampling  temperature")

    sweep_p = sub.add_parser("sweep", help = 'Run a temperature sweep(placeholder)')
    sweep_p.add_argument("--prompt", default='prompt/hello.txt', help = 'path to prompt file')
    sweep_p.add_argument('--temps', default = '0.0, 0.3, 0.7, 1.0', help = 'comma-separted temperature')

    return parser

def main(argv: list[str] | None=None) ->int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        print(f"Run placeholder | prompt = {args.prompt} | temperature = {args.temperature}")
        return 0

    if args.command == 'sweep':
        temps = [t.strip() for t in args.temps.split(',') if t.strip()]
        print(f"SWEEP placeholder | prompt = {args.prompt} | temps = {temps}")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())