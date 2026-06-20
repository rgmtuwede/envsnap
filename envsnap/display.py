import re

SENSITIVE_PATTERNS = re.compile(r"(KEY|SECRET|PASSWORD|TOKEN|CREDENTIAL|API)", re.I)

class Display:
    def __init__(self, console):
        self.console = console

    def show_snapshots(self, snaps):
        if not snaps:
            self.console.print("[yellow]No snapshots saved.[/]")
            return
        for s in snaps:
            icon = "\U0001f512" if s["encrypted"] else "\U0001f4f8"
            self.console.print(f"  {icon} {s['name']:<20} {s['count']} vars  ({s['created'][:10]})")

    def show_diff(self, a, b, name_a, name_b):
        all_keys = sorted(set(list(a.keys()) + list(b.keys())))
        for k in all_keys:
            if k not in a:
                self.console.print(f"  [green]+ {k}: {b[k]}[/]  (only in {name_b})")
            elif k not in b:
                self.console.print(f"  [red]- {k}: {a[k]}[/]  (only in {name_a})")
            elif a[k] != b[k]:
                self.console.print(f"  [yellow]~ {k}: {a[k][:30]}... -> {b[k][:30]}...[/]")
            else:
                self.console.print(f"  [dim]= {k}[/]")

    def show_masked(self, env):
        for k, v in sorted(env.items()):
            if SENSITIVE_PATTERNS.search(k):
                masked = v[:2] + "*" * (len(v) - 4) + v[-2:] if len(v) > 4 else "****"
                self.console.print(f"  {k}={masked}  [dim]\U0001f512[/]")
            else:
                self.console.print(f"  {k}={v}")
