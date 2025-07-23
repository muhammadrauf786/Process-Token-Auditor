import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

# Processes that should typically drop root privileges
LOW_PRIV_APPS = {'nginx', 'apache2', 'httpd', 'node', 'redis-server', 'mysqld', 'postgres'}

def load_processes(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading processes: {e}")
        sys.exit(1)

def check_privileges(processes: list) -> list:
    findings = []
    
    for proc in processes:
        cmd = proc.get('cmd', '').lower()
        uid = proc.get('uid', -1)
        
        # Check if the command matches a conventionally low-privilege app running as root
        if uid == 0:
            for app in LOW_PRIV_APPS:
                if app in cmd:
                    findings.append(proc)
                    break
                    
    return findings

def ai_hardening_plan(finding: dict) -> str:
    if not openai:
        return "OpenAI not installed. Hardening plan skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Hardening plan skipped."

    openai.api_key = api_key
    
    prompt = f"""You are a Linux Security Expert.
The following process was found running as root (UID 0) on a Linux server:
Command: {finding.get('cmd')}
PID: {finding.get('pid')}

This process typically should not run as root to adhere to the Principle of Least Privilege.
Provide a 2-3 sentence explanation of the risk (e.g., privilege escalation if the app is compromised) and suggest how to configure it to run as a non-root user (e.g., systemd User/Group settings).
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a Linux system hardening tool."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Process Token Auditor (Smart Privilege Escalation Check)")
    parser.add_argument("--processes", type=str, required=True, help="Path to JSON file containing process list")
    args = parser.parse_args()

    print(f"[*] Loading process list from {args.processes}...")
    processes = load_processes(args.processes)
    
    print("[*] Analyzing process privileges...")
    findings = check_privileges(processes)
    
    if not findings:
        print("[+] No dangerous root-level processes detected among known user apps.")
        sys.exit(0)
        
    print(f"[!] Found {len(findings)} potentially misconfigured processes running as root.")
    
    results = []
    for f in findings:
        print(f"Requesting AI hardening plan for: {f.get('cmd')}")
        plan = ai_hardening_plan(f)
        results.append({
            "process": f,
            "ai_hardening_plan": plan
        })
        
    print("\n--- Privilege Escalation Audit Report ---")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
