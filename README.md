# HaptiMirror Systems

### 🩺 Cross-Modal Neurological Therapy for Phantom Limb Pain

HaptiMirror is an ultra-low-cost, open-source neuro-rehabilitation platform built for **PEC Hacks 4.0**. It bridges the massive medical accessibility gap between passive traditional mirror therapy and expensive clinical VR setups by delivering real-time visual mirroring synchronized with localized wearable haptic feedback.

---

## 💡 The Core Concept
Following an amputation, up to 80% of individuals suffer from **Phantom Limb Pain (PLP)**. When the brain sends motor signals to a missing limb and receives no sensory confirmation in return, the central nervous system experiences a neurological glitch, translating the silence into chronic, burning cramps.

**HaptiMirror resets this loop in 3 steps:**
1. **The Visual Mirror:** The laptop camera mirrors the user's intact arm movements horizontally, visually tricking the brain into believing the missing limb has returned.
2. **The Tracker Engine:** A high-speed tracking script monitors specific anchor points on the wearable sleeve to track positioning matrices without lag.
3. **The Haptic Loop:** The moment movement coordinates are reached, the system fires an instantaneous serial signal to an Arduino-powered sleeve, delivering localized physical vibration to the skin. This multisensory confirmation breaks the neurological pain loop.

---

## 🔌 Hardware Architecture & Circuit Components
The prototype is engineered to maximize affordability, costing under **₹500 ($6)** to assemble completely out of open-source hobbyist electronics:

*   **Microcontroller:** Arduino Uno R3 / Nano (C++ Firmware)
*   **Actuators:** 5V ERM Coin/Pancake Vibration Motors
*   **Driver Sub-Circuit:** BC547 NPN Transistors & 1K Ohm Resistors
*   **Wearable Rigging:** Elastic Fabric Sports Wristband Setup
*   **Connection Layer:** 400-Point Solderless Breadboard & Male-to-Male Jumper Wires

---

## 💻 Tech Stack
*   **Frontend Processing:** Python 3.13 / OpenCV Computer Vision Framework
*   **Hardware Interface Layer:** PySerial API Interface
*   **Firmware Layer:** Low-Level C++ Firmware Instruction Arrays

---

## 🛠️ Step-by-Step Installation & Home Testing

### 1. Hardware Firmware Flash
1. Open the `HaptiMirror_Firmware.ino` file inside the official **Arduino IDE**.
2. Connect your Arduino Uno board to your laptop using your USB cable interface.
3. Select your targeted COM port row line, and click **Upload**.

### 2. Software Tracking Setup
Ensure your local Python environment has the necessary rendering dependencies installed by running:
```bash
pip install opencv-python numpy pyserial
```

### 3. Execution
Run the primary local test wrapper script to launch your mirror tracking dashboard viewport:
```bash
python test_mirror.py
```
*   *Testing Note:* Tape a small patch of blue target material onto your fabric sleeve anchor points to engage the low-latency position tracker tracking array! Press `q` to safely close the viewport.
