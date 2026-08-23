# LoRa BER

Helper library and experiment scripts for measuring the **Bit Error Rate (BER)** and
**Message Error Rate (MER)** of LoRa links, both in GNU Radio simulation and in
over-the-air campaigns with SDR hardware.

The reusable code lives in the `lora_ber` package (formerly `tcc`); the top-level
`simulation/` and `pratica/` folders hold the GNU Radio flowgraphs and the campaign
runners that drive it.

## Layout

```
src/lora_ber/          the installable package
  Configurations.py    config.ini + argparse parameter handling
  SimpleLogger.py      global/local logging helper
  functions.py         BER/MER computation, file and dataset helpers
  stats.py             theoretical BER curves, correlation
  graphs.py            Plotly/Dash dashboards (optional extra)
  alarm.wav            end-of-run sound, exposed as lora_ber.ALARM_SOUND
simulation/            GNU Radio simulated TX/RX campaigns
pratica/               over-the-air campaigns (LimeSDR, RTL-SDR, Arduino nodes)
```

## Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .            # library only
pip install -e ".[graphs]"  # plus the Dash/Plotly dashboards
```

Or, from the pinned list:

```bash
pip install -r requirements.txt
pip install -e . --no-deps
```

`gmpy2` needs the GMP/MPFR/MPC headers; on Debian/Ubuntu:

```bash
sudo apt install libgmp-dev libmpfr-dev libmpc-dev
```

The end-of-run alarm sound (`sound=True` in `config.ini`) is played through a
command line player — `pw-play`, `paplay`, `aplay`, `ffplay` or `play`,
whichever is found first. If none is installed the alarm is skipped with a
warning; everything else works unchanged.

Note that the GNU Radio bindings used by `simulation/` and `pratica/` are **not**
pip-installable dependencies — install GNU Radio and `gr-lora_sdr` separately.

## Usage

```python
from lora_ber import functions as f, stats
from lora_ber import Configurations as config

conf = config.Configurations('config.ini')
ber = f.compute_ber(message, tx_file_path, rx_file_path)
snr, theoretical = stats.theoric_BER(sf=7)
```
