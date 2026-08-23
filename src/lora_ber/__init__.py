"""LoRa BER: helpers for LoRa BER/MER simulation and SDR measurement campaigns."""

from importlib import resources

__version__ = "0.1.0"

#: Path to the alarm sound shipped with the package, meant to be handed to
#: :func:`lora_ber.functions.play_sound_multiple_times`.
ALARM_SOUND = str(resources.files(__name__) / "alarm.wav")

__all__ = [
    "ALARM_SOUND",
    "Configurations",
    "SimpleLogger",
    "functions",
    "graphs",
    "stats",
    "__version__",
]


def __getattr__(name):
    # Submodules are imported on first access so that, for example, importing
    # lora_ber.stats does not require the Dash/Plotly extras used by graphs.
    if name in ("Configurations", "SimpleLogger", "functions", "graphs", "stats"):
        import importlib

        return importlib.import_module(f"{__name__}.{name}")
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
