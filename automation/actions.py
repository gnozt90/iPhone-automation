# iOS Shortcut action builders.
# Each function returns a dict matching the Shortcuts plist action format.

def open_app(bundle_id: str) -> dict:
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.openapp",
        "WFWorkflowActionParameters": {
            "WFAppIdentifier": bundle_id,
        },
    }


def delay(seconds: float) -> dict:
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.delay",
        "WFWorkflowActionParameters": {
            "WFDelayTime": float(seconds),
        },
    }


def show_notification(title: str, body: str, sound: bool = True) -> dict:
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.notification",
        "WFWorkflowActionParameters": {
            "WFNotificationActionTitle": title,
            "WFNotificationActionBody": body,
            "WFNotificationActionSound": sound,
        },
    }


def set_brightness(level: int) -> dict:
    """level: 0–100"""
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.setbrightness",
        "WFWorkflowActionParameters": {
            "WFBrightness": max(0.0, min(1.0, level / 100.0)),
        },
    }


def set_volume(level: int) -> dict:
    """level: 0–100"""
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.setvolume",
        "WFWorkflowActionParameters": {
            "WFVolume": max(0.0, min(1.0, level / 100.0)),
        },
    }


def wait_to_return() -> dict:
    """Pause the shortcut until the user comes back to Shortcuts."""
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.waittoreturn",
        "WFWorkflowActionParameters": {},
    }


def play_sound() -> dict:
    return {
        "WFWorkflowActionIdentifier": "is.workflow.actions.playsound",
        "WFWorkflowActionParameters": {},
    }
