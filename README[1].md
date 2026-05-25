# 👟 Smart Shoe Posture Monitor

A real-time foot posture detection system built with an **ESP32** microcontroller and **FSR (Force Sensitive Resistor)** sensors embedded in a shoe insole. Detects pronation, supination, heel/toe lean, and normal gait using 6 pressure sensors.

---

## 📸 Demo

> *(Add a photo or short video of your shoe insole here)*

---

## 🔍 Features

- Real-time posture classification at 2 readings/second
- Detects 5 posture states: **Normal, Over-Pronation, Supination, Leaning Forward, Leaning Back**
- Weight-based global sensitivity scaling (55–85 kg range)
- Per-sensor fine-tuning via sensitivity multipliers
- Averaged ADC sampling (5 samples/reading) to reduce noise
- Clean serial output for monitoring via Thonny or any terminal

---

## 🧩 Hardware Required

| Component | Quantity |
|---|---|
| ESP32 Development Board | 1 |
| FSR 402 / FSR 406 Sensors | 6 |
| 10kΩ Resistors (pull-down) | 6 |
| Flexible wires | As needed |
| Shoe insole / foam base | 1 |

---

## 📍 Sensor Placement & Pin Mapping

```
         TOE
    ┌────────────┐
    │ OUT_L IN_L │   ← Forefoot (lateral & medial)
    │            │
    │ OUT_R IN_R │   ← Midfoot (lateral & medial)
    │            │
    │    HEEL    │   ← Heel centre
    └────────────┘
```

| Sensor | GPIO Pin |
|---|---|
| Inner Left | 33 |
| Outer Left | 35 |
| Inner Right | 32 |
| Outer Right | 34 |
| Heel | 25 |
| Toe | 26 |

---

## ⚡ Circuit Diagram

Each FSR is wired as a **voltage divider**:

```
3.3V ──── FSR ──── GPIO (ADC) ──── 10kΩ ──── GND
```

---

## 🛠 Software Setup

### 1. Flash MicroPython to ESP32

Download MicroPython firmware from [micropython.org](https://micropython.org/download/esp32/) and flash:

```bash
pip install esptool
esptool.py --chip esp32 erase_flash
esptool.py --chip esp32 --baud 460800 write_flash -z 0x1000 esp32-firmware.bin
```

### 2. Upload Project Files

Using **Thonny IDE** (recommended) or `ampy`:

```bash
pip install adafruit-ampy
ampy --port /dev/ttyUSB0 put main.py
ampy --port /dev/ttyUSB0 put config.py
```

### 3. Run

Open Thonny, connect to your ESP32, and press **Run** — or simply power the board (main.py runs automatically on boot).

---

## 📊 Serial Output Example

```
Select Weight Category:
1 → 55–65 kg
2 → 65–75 kg
3 → 75–85 kg
Enter category number: 2
Weight scale applied: 0.85

👟 SMART SHOE POSTURE MONITOR
IN_L | OUT_L | IN_R | OUT_R | HEEL | TOE | POSTURE
---------------------------------------------------------------------------
1240 |  980 | 1310 | 1020 |  430 |  870 | NORMAL
1380 |  750 | 1450 |  790 |  410 |  920 | OVER-PRONATION
 890 | 1420 |  910 | 1480 |  390 |  810 | SUPINATION
```

---

## ⚙️ Configuration & Calibration

Edit `config.py` to tune behaviour without touching the main logic:

| Parameter | Default | Description |
|---|---|---|
| `PRONATION_TH` | 1150 | Inner/outer imbalance to flag pronation |
| `HEEL_TOE_TH` | 850 | Heel/toe delta to flag forward/back lean |
| `FOOT_OFF_TH` | 800 | Total force below which foot is "off" |
| `DEAD_ZONE` | 500 | Minimum diff to classify pronation |
| `SENS_*` | 0.5–1.0 | Per-sensor sensitivity multipliers |

---

## 🧠 Posture Classification Logic

```
total_force < FOOT_OFF_TH         → FOOT OFF
inner - outer < -PRONATION_TH     → SUPINATION
inner - outer >  PRONATION_TH     → OVER-PRONATION
toe > heel + HEEL_TOE_TH          → LEANING FORWARD
heel > toe + HEEL_TOE_TH          → LEANING BACK
abs(diff) < DEAD_ZONE             → NORMAL
```

---

## 📁 Project Structure

```
smart-shoe-posture-monitor/
├── main.py          # Main application loop
├── config.py        # All tunable parameters
├── README.md        # This file
├── .gitignore       # MicroPython gitignore
└── LICENSE          # MIT License
```

---

## 🔮 Future Improvements

- [ ] Bluetooth / BLE data streaming to phone
- [ ] OLED display on shoe for live feedback
- [ ] Data logging to SD card or CSV over USB
- [ ] Mobile app dashboard (React Native / Flutter)
- [ ] ML-based gait classification

---

## 📄 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

## 🙋 Author

> Add your name, college/institution, and a link to your LinkedIn or GitHub profile here.
