import argparse
from prompt_lab.model import ModelConfig, get_model
from pathlib import Path
from datetime  import datetime
import glob
import json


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

    batch_p = sub.add_parser('batch', help='Run a batch of prompts(JSONL or glob files)')
    batch_p.add_argument("--prompts", default = 'prompts/*.jsonl', help = 'Path to jsonl or glob files')
    batch_p.add_argument("--temps", default='0.0,0.3,0.7', help = 'Comma-separated temperatures')
    #batch_p.set_defaults(func = cmd_batch)


    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "run":
        prompt_text = Path(args.prompt).read_text(encoding = "utf-8")

        cfg = ModelConfig(temperature=args.temperature)
        model = get_model(cfg)

        response = model.generate(prompt_text, cfg)
        print(response)
        return 0

    elif args.command == "sweep":

        prompt_text = Path(args.prompt).read_text(encoding="utf-8")

        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = Path("outputs") / "runs" /ts
        run_dir.mkdir(parents= True, exist_ok = True)
        temps = [float(t.strip()) for t in args.temps.split(",") if t.strip()]

        for t in temps:
            cfg = ModelConfig(temperature = t)
            model = get_model(cfg)
            response = model.generate(prompt_text, cfg)
            out_path = run_dir / f"temp_{t:.1f}.txt"
            out_path.write_text(response, encoding = 'utf-8') 

            
            print("=" * 60)
            print(f"TEMPERATURE = {t}")
            print(response)

        print(f"\nSaved run artifacts to: {run_dir}\n")


        summary = {"timestamp": ts, "prompt_path":args.prompt, "temps" : temps,"model_name": cfg.model_name}
        (run_dir/"summary.json").write_text(json.dumps(summary, indent = 2), encoding='utf-8')

        return 0

        

    elif args.command == 'batch':
        print('this is working')
    
        temps = [float(t.strip()) for t in args.temps.split(",") if t.strip()]

        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = Path("outputs") / "runs" /ts / "batch"
        run_dir.mkdir(parents= True, exist_ok = True)

        pattern = args.prompts
        p = Path(pattern)

        if p.exists() and p.is_file():
            prompt_paths = [p]
        else: 
            matches = glob.glob(pattern, recursive = True)
            prompt_paths= [Path(m) for m in matches]

        if not prompt_paths:
            raise FileNotFoundError(f"no prompt files found for: {args.prompts}")

        print(f"Found {len(prompt_paths)} prompt file(s)")
        for p in prompt_paths:
            print(f"- {p}")

        prompts = []
        for path in prompt_paths:
            with path.open('r', encoding= "utf-8") as f:
                for i,line in enumerate(f, start= 1):
                    line = line.strip() 
                    if not line:
                        continue
                    obj = json.loads(line)
                    text = obj.get("text","").strip()
                    name = (obj.get("name") or f"{path.stem}_{i}").strip()
                    if not text:
                        raise ValueError(f"{path}:{i} missing/empty 'text'") 
                    prompts.append({"name": name, "text": text})
        
        print(f"loaded {len(prompts)} prompt(s) from JSONL")

        print(f"Batch run: temps: {temps}")
        print(f"Output: {run_dir}")

        return 0
        

    else:


        return 2


if __name__ == "__main__":
    raise SystemExit(main())
