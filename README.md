# EnvSnap 📸

Capture, compare, and restore environment variable snapshots across systems.

## Features
- Snapshot current environment variables to encrypted file
- Compare snapshots between environments (dev/staging/prod)
- Restore environment from snapshot
- Diff two snapshots side-by-side
- Mask sensitive values (API keys, passwords)
- Export to .env, JSON, or YAML format
- Environment profiles management

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
envsnap capture --name "production"              # Snapshot current env
envsnap list                                      # List saved snapshots
envsnap restore "production"                      # Restore env from snap
envsnap diff "production" "staging"               # Compare two snapshots
envsnap export "production" --format dotenv       # Export as .env file
envsnap mask "production"                         # Mask sensitive vars
```

## License
MIT
