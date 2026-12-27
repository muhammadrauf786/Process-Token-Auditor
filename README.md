# Process Token Auditor: Seven Name Root Process Sketch

A small Python checker that reads a supplied JSON process list, flags seven familiar applications running with uid zero, and asks a model for a hardening plan.

Full write-up: https://muhammadrauf.com/root-process-auditor-python-least-privilege/

## Honest scope, read first

Verified on 2026-12-27: this is not a process token audit. It never reads a live process table, proc filesystem, capabilities, namespaces, groups, parent chain, or systemd unit. The complete rule is integer uid zero plus one substring from nginx, apache2, httpd, node, redis-server, mysqld, and postgres anywhere in the command. A root backup with node_modules in its path, anode-monitor, and mypostgresbackup are flagged. Tomcat as root and an unknown root shell are clean. Uid as text zero passes, uid false is flagged, missing uid or command passes. Malformed record shapes crash. Findings and clean results both exit zero. Command text reaches the model prompt verbatim, so use synthetic lists only. Live model behaviour was not verified; fake replies forced empty choices and empty content.

## Features

- JSON process list parsing with pid, uid, and cmd records
- Seven application substring checks for uid zero
- AI hardening plan suggestion per finding
- Honest degradation when the model package or key is missing
- One unit test covering init, worker, and master shapes

## Installation

```bash
git clone https://github.com/muhammadrauf786/Process-Token-Auditor.git
cd Process-Token-Auditor
pip install -r requirements.txt
python src/process_auditor.py --processes processes.json
```

Use synthetic process lists only. Set OPENAI_API_KEY only if you accept the prompt behaviour above. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Probes on 2026-12-27 verified substring false alarms, Tomcat and root shell misses, uid type traps, malformed shape crashes, and findings exiting zero.

## Limitations

- No live collection, token, capability, namespace, or unit evidence
- Substring matching instead of executable and role matching
- Unknown root processes and non-root capability risk missed
- No severity, evidence model, or pipeline exit codes
- Banner lines before JSON output

## Contributing

See CONTRIBUTING.md. Live evidence collection and capability decoding come before new names.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
