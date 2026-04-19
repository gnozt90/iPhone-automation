# iPhone Daily Automation

A Python tool that generates native iOS `.shortcut` files from a simple YAML config. Install the generated shortcuts on your iPhone and schedule them to run automatically every day — no jailbreak required.

## How It Works

1. Edit `config.yaml` to define your daily automations (which apps to open, when, and what to do).
2. Run `generate_shortcuts.py` to produce `.shortcut` files in the `shortcuts/` folder.
3. AirDrop (or iCloud Drive) the files to your iPhone and tap **Add Shortcut**.
4. In the Shortcuts app, create a time-based **Automation** that triggers each shortcut daily.

## Requirements

- Python 3.9+
- PyYAML (`pip install -r requirements.txt`)
- iPhone running iOS 14 or later with the **Shortcuts** app

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Generate all shortcuts defined in config.yaml
python generate_shortcuts.py

# Use a different config file
python generate_shortcuts.py -c my_config.yaml

# List all built-in app names available for use in config.yaml
python generate_shortcuts.py --list-apps
```

Generated files appear in `shortcuts/`. The script also prints step-by-step transfer instructions.

## Configuration (`config.yaml`)

Each entry under `automations:` becomes one `.shortcut` file:

```yaml
automations:
  my_routine:
    name: "My Routine"          # Shortcut name shown on iPhone
    icon_color: "blue"          # red orange yellow green teal blue purple pink gray
    icon_glyph: "star"          # sun moon star heart list bell clock briefcase fitness
    suggested_time: "08:00"     # Informational only — schedule is set on iPhone
    actions:
      - type: notification
        title: "Hello!"
        body:  "Starting routine"
        sound: true
      - type: set_brightness
        level: 75               # 0–100
      - type: set_volume
        level: 60               # 0–100
      - type: open_app
        app: weather            # name from --list-apps, or a full bundle ID
      - type: wait_to_return    # pause until user comes back to Shortcuts
      - type: open_app
        app: calendar
      - type: delay
        seconds: 3
      - type: play_sound
```

### Included example automations

| Shortcut | Suggested time | What it does |
|---|---|---|
| Morning Routine | 07:00 | Notification → brightness up → Weather → Calendar → News |
| Exercise Reminder | 06:30 | Notification → volume up → Fitness → Health |
| Productivity Check | 09:00 | Notification → Calendar → Reminders → Mail |
| Evening Wind-Down | 21:00 | Notification → dim screen → quiet volume → Reminders → Notes |

## Scheduling on iPhone

After installing a shortcut:

1. Open **Shortcuts** → tap **Automation** tab.
2. Tap **+** → **Create Personal Automation**.
3. Choose **Time of Day**, set your time, and select **Daily**.
4. Tap **Next** → **Run Shortcut** → pick your shortcut.
5. Toggle **Ask Before Running** **off** for fully silent execution.
6. Tap **Done**.

## Project Layout

```
iPhone-automation/
├── config.yaml              # Edit this to define your automations
├── generate_shortcuts.py    # Run this to build .shortcut files
├── requirements.txt
├── automation/
│   ├── actions.py           # Action builder functions
│   ├── app_ids.py           # Built-in app name → bundle ID map
│   └── shortcut_builder.py  # Assembles and writes the plist file
└── shortcuts/               # Generated .shortcut files go here
```
