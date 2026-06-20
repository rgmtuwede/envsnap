import click
from envsnap.store import SnapshotStore
from envsnap.display import Display
from rich.console import Console

console = Console()
store = SnapshotStore()
display = Display(console)

@click.group()
def cli():
    """EnvSnap - Environment snapshot manager"""
    pass

@cli.command()
@click.option("-n", "--name", required=True, help="Snapshot name")
@click.option("--encrypt", is_flag=True, help="Encrypt sensitive values")
def capture(name, encrypt):
    """Capture current environment"""
    import os
    env = dict(os.environ)
    store.save(name, env, encrypted=encrypt)
    console.print(f"[green]\U0001f4f8 Captured {len(env)} variables as '{name}'[/]")

@cli.command("list")
def list_snaps():
    """List saved snapshots"""
    snaps = store.list_all()
    display.show_snapshots(snaps)

@cli.command()
@click.argument("name")
def restore(name):
    """Restore environment from snapshot"""
    env = store.load(name)
    import os
    for k, v in env.items():
        os.environ[k] = v
    console.print(f"[green]\u2705 Restored {len(env)} variables from '{name}'[/]")

@cli.command()
@click.argument("name_a")
@click.argument("name_b")
def diff(name_a, name_b):
    """Compare two snapshots"""
    a = store.load(name_a)
    b = store.load(name_b)
    display.show_diff(a, b, name_a, name_b)

@cli.command()
@click.argument("name")
@click.option("--format", "fmt", type=click.Choice(["dotenv","json","yaml"]), default="dotenv")
@click.option("-o", "--output", default=None)
def export(name, fmt, output):
    """Export snapshot to file"""
    env = store.load(name)
    path = store.export(name, env, fmt, output)
    console.print(f"[green]\U0001f4e6 Exported to {path}[/]")

@cli.command()
@click.argument("name")
def mask(name):
    """Show snapshot with masked sensitive values"""
    env = store.load(name)
    display.show_masked(env)

if __name__ == "__main__":
    cli()
