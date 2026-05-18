# ================= IMPORT LIBRARIES ================= #
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import pyttsx3
import random
import datetime
import threading
import difflib

# ================= VOICE ENGINE (THREAD-SAFE) ================= #
def speak(text):
    """Fires text-to-speech inside a daemon background thread to keep UI reactive."""
    voice_thread = threading.Thread(target=lambda: _speak_worker(text), daemon=True)
    voice_thread.start()

def _speak_worker(text):
    try:
        temp_engine = pyttsx3.init()
        temp_engine.say(text)
        temp_engine.runAndWait()
    except Exception:
        pass

# ================= ULTRA-GRANULAR ROBOTICS DATABASE ================= #
projects = {
    "line follower robot": {
        "microcontrollers": [
            "Arduino UNO R3 Development Board", 
            "High-Quality USB Type-B Programming Cable",
            "Atmega328P Microcontroller IC (Pre-flashed with Bootloader)"
        ],
        "sensors_modules": [
            "2x IR Sensor Modules (LM393 Comparator + Photo-diode Pair)", 
            "Adjustable Sensor Mounting Under-Bracket Array"
        ],
        "actuators_drivers": [
            "L298N Dual H-Bridge Motor Driver Module with Heavy Heat-Sink", 
            "2x Dual-Shaft BO DC Gear Motors (150 RPM, High-Torque)"
        ],
        "power_mechanical": [
            "2S 7.4V 2200mAh Li-ion Rechargeable Battery Pack", 
            "Balanced 2S Li-ion Battery Charger Circuit Module",
            "2x High-Traction Rubber-Tread Wheels", 
            "1x Low-Friction Omnidirectional Castor Wheel", 
            "Dual-Layer Laser-Cut Acrylic Chassis Plate", 
            "20x Premium Jumper Wires (10x Male-to-Male, 10x Male-to-Female)", 
            "M3 Stainless Steel Nut & Bolt Spacers Structural Set"
        ],
        "mistakes": [
            "Wrong IR sensor ground line alignment creating a logic high loop", 
            "Connecting DC motors directly to Arduino pins (will fry the board MCU)"
        ],
        "suggestions": [
            "Deploy a high-drain rechargeable Li-ion pack instead of alkaline 9V cells", 
            "Finely tune the precision onboard trimmer potentiometers for ambient light calibration"
        ],
        "procedure": [
            "MOUNT MECHANICAL DRIVES: Align and bolt the two BO DC gear motors onto the designated bottom rear structural slots of the lower acrylic chassis deck using M3 long screws and matching hex nuts.",
            "STEERING RIGGING: Securely mount the smooth-rolling omnidirectional castor wheel onto the front-center bottom chassis plate to function as a low-friction stabilizing pivot.",
            "LOGIC DEPLOYMENT: Mount the Arduino UNO core board and the L298N motor driver module onto the top surface of the main chassis deck using nylon standoffs to isolate electrical tracks.",
            "DRIVE WIRING: Route the two terminal wires from the left DC motor directly into the L298N OUT1 and OUT2 screw blocks. Connect the right DC motor wires to OUT3 and OUT4 terminal paths.",
            "MCU CONTROL LINKS: Run four Male-to-Female jumper lines from the L298N control logic pins (IN1, IN2, IN3, IN4) directly over to Arduino Digital Input/Output PWM Pins 5, 6, 9, and 10.",
            "SENSOR FIXING: Attach the two IR sensor modules beneath the forward nose bumper line, spacing them roughly 2-3 cm apart, oriented downward to read the floor plane track.",
            "SENSOR BUS LINK: Terminate the sensor VCC and GND lines to the Arduino 5V and GND pins. Route the Left Sensor DO (Digital Output) to Arduino Pin 2, and the Right Sensor DO to Arduino Pin 3.",
            "COMMON GROUND INFRASTRUCTURE: Connect the external 7.4V battery pack positive terminal directly into the L298N 12V terminal block. Tie the battery ground, L298N ground, and Arduino GND pin into a single unified reference ground junction node.",
            "CALIBRATION RUNS: Power up the system, place the chassis over a high-contrast dark electrical tape track, and turn the onboard potentiometer screws until the status LEDs cleanly trip on the line."
        ]
    },
    "obstacle avoiding robot": {
        "microcontrollers": [
            "Arduino UNO R3 Master Board", 
            "Atmega328P 8-Bit RISC Processing Architecture Core",
            "Solid Core USB Shielded Upload Cable"
        ],
        "sensors_modules": [
            "HC-SR04 Ultrasonic Sonar Sensor Module (4-Pin Variant)", 
            "SG90 Micro Servo Motor Assembly (Full 180-Degree Rotation)"
        ],
        "actuators_drivers": [
            "L293D Quad High-Current Half-H Motor Driver Shield (Piggybacked directly on UNO)"
        ],
        "power_mechanical": [
            "Heavy-Duty 9V DC Barrel Jack Power Adapter Cable", 
            "2x High-Grip Bright Yellow Plastic Smart Car Wheels", 
            "Reinforced Multi-Purpose Polycarbonate Chassis Plate", 
            "8x Female-to-Female Breadboard Extension Jumpers", 
            "High-Adhesion Double-Sided Mechanical Foam Tape Set"
        ],
        "mistakes": [
            "Loose sensor jumper connections causing infinite echo loop faults", 
            "Using a weak standard 9V battery which causes the microcontroller to continually reset when motors draw current"
        ],
        "suggestions": [
            "Utilize a rigid acrylic or carbon-fiber frame to reduce vibrations affecting the sonar field", 
            "Solder an active 5V Piezo buzzer module onto the board for real-time auditory navigation alerts"
        ],
        "procedure": [
            "MOTOR CHASSIS COUPLING: Securely mount the left and right yellow drive motors onto the lower frame rails, and press fit the high-traction rubber wheels firmly onto the grooved D-shaft axles.",
            "SHIELD INTEGRATION: Align the header rows of the L293D motor driver shield precisely over the top of the Arduino UNO development board, and firmly press down to stack them together seamlessly.",
            "SERVO ANCHORING: Mount the SG90 micro servo motor to the top forward-most edge of the main chassis deck, positioning it to point exactly straight ahead (90 degrees).",
            "SONAR ARRAY RIGGING: Press fit the HC-SR04 ultrasonic sensor module directly into its custom plastic mounting bracket, and secure the bracket base onto the top output horn of the servo motor.",
            "SONAR BUS CONFIGURATION: Run jumper connections from the HC-SR04 Echo and Trigger pins over to the analog breakouts on the L293D shield, mapping them to Analog Ports A0 and A1.",
            "MOTOR DRIVER TERMINATION: Strip the wire ends of the left drive motor and lock them into screw terminal block M1 on the shield frame. Attach the right side motor wires securely into block M2.",
            "POWER ARCHITECTURE PATH: Wire an external high-current battery pack source straight into the screw-clamped External Power terminals of the driver shield. Verify that the power selection jumper is set to 'EXT'.",
            "FIRMWARE LOAD & CALIBRATION: Connect your PC via USB, upload the obstacle-avoidance control routine, verify the servo centers accurately, and test the distance thresholds to trip the reverse-and-turn cycle."
        ]
    },
    "bluetooth robot": {
        "microcontrollers": [
            "Arduino UNO System Core Board", 
            "Atmel AVR High-Performance Processing Unit IC",
            "USB Serial Communication Interface Cable"
        ],
        "sensors_modules": [
            "HC-05 Bluetooth Wireless Transceiver Module (Serial Port Profile Protocol)", 
            "4x 1k-Ohm Metal Film Resistors (Assembled as a 5V-to-3.3V Logic Level Voltage Divider)"
        ],
        "actuators_drivers": [
            "L298N Dual Heavy-Duty H-Bridge Motor Driver Module with Metal Heat Sink", 
            "4x 5V High-Torque All-Metal DC Geared Motors"
        ],
        "power_mechanical": [
            "11.1V 3S 25C LiPo High-Drain Rechargeable Battery Source", 
            "4x Wide Multi-Surface Textured All-Terrain Robot Tires", 
            "4WD Heavy-Duty Anodized Aluminum Extended Chassis Deck", 
            "Multi-Color Stranded Core Hookup Wire Pack",
            "XT60 Male/Female Power Connector Cable Harness"
        ],
        "mistakes": [
            "Crossing the TX and RX lines directly without establishing a proper 3.3V voltage safety drop", 
            "Attempting to pair devices while the phone's Bluetooth module is completely unpowered"
        ],
        "suggestions": [
            "Download and use a customized Android/iOS controller layout application for precise steering", 
            "Incorporate vocal recognition algorithms inside the smartphone software suite for hands-free voice drive"
        ],
        "procedure": [
            "4WD CHASSIS ASSEMBLY: Bolt down all four all-metal geared DC motors onto the heavy-duty 4WD aluminum chassis plate using the included industrial brackets and lock nuts.",
            "WHEEL COUPLING: Securely lock the four wide, all-terrain tires onto the motor shafts by tightening the set-screws on each hub profile.",
            "PARALLEL MOTOR BUSPING: Splice the positive and negative wires of the two left-side motors together into a single pair. Repeat this step for the two right-side motors to create twin driving banks.",
            "DRIVER WIRING: Insert the combined left-side motor wires into L298N OUT1/OUT2 block terminals. Clamp the right-side pair tightly into the L298N OUT3/OUT4 terminals.",
            "VOLTAGE DIVIDER PROTECTION: On a mini breadboard, chain the 1k-Ohm resistors together to construct a voltage divider. Run the Arduino TX (Pin 1) wire through it to drop the 5V logic signal down to a safe 3.3V tier before routing it into the HC-05 RX pin.",
            "SERIAL DATA LINKS: Connect the HC-05 TX pin directly to the Arduino RX pin (Pin 0). Ensure the ground pin of the Bluetooth module is tied to the main terminal system ground.",
            "POWER BUS EXECUTION: Run the main leads of the 11.1V LiPo pack into the L298N 12V and Ground screw blocks, and pass a tap line from the L298N 5V output port to power up the Arduino UNO board.",
            "ISOLATED FIRMWARE FLASHING: Unplug the HC-05 module's power lead to clear the hardware serial lines. Connect your computer via USB, upload the serial control sketch, and then reconnect the Bluetooth power line.",
            "PAIRING APPLICATION SYNC: Fire up your smartphone app, search for local discoverable devices, choose 'HC-05', and type the default factory initialization pairing passcode: 1234."
        ]
    },
    "drone project": {
        "microcontrollers": [
            "APM 2.8 Open-Source Flight Controller Unit Module", 
            "Multi-Layer Copper Esc Power Distribution Board (PDB)"
        ],
        "sensors_modules": [
            "Neo-M8N High-Precision GPS Module with Folding Antenna Mast Support", 
            "6-Axis Low-Noise Internal Gyroscope & Accelerometer IMU Engine"
        ],
        "actuators_drivers": [
            "4x 30A Opto-Isolated Electronic Speed Controllers (ESC) with BEC", 
            "4x 2212 1000KV High-Efficiency Brushless DC Motors"
        ],
        "power_mechanical": [
            "11.1V 2200mAh 3S 35C LiPo High-Discharge Power Battery Pack", 
            "2x 1045 High-Efficiency Clockwise (CW) Rotating Propellers", 
            "2x 1045 High-Efficiency Counter-Clockwise (CCW) Rotating Propellers", 
            "F450 Glass-Fiber Composite Quadcopter Frame Base Kit", 
            "Heavy-Gauge Male XT60 Connector Lead wire", 
            "Industrial Strength Nylon Zip Ties Pack"
        ],
        "mistakes": [
            "Mounting the propellers upside-down or mixing up CW and CCW motor slots", 
            "Drawing massive current without adequate wire gauges, causing severe battery heat issues"
        ],
        "suggestions": [
            "Implement full automated way-point mission navigation profiles using desktop ground stations", 
            "Install a 3-axis stabilized brushless gimbal and camera rig for high-resolution video mapping"
        ],
        "procedure": [
            "PDB POWER SOLDERING: Solder the heavy gauge positive (red) and negative (black) power input lines of all four 30A ESC modules directly onto the wide copper bus pads of the central Power Distribution Board (PDB).",
            "FRAME RIVETING: Securely bolt the assembled PDB core module dead-center between the top and bottom main core plates of the F450 quadcopter frame structure.",
            "BRUSHLESS MOTOR ANCHORING: Lock the four 2212 brushless motors onto the outer tip plates of the colored frame arms using specialized high-tensile thread-locking machine screws.",
            "THREE-PHASE CONNECTION: Route and connect the three-phase wire leads extending from each motor directly into the corresponding output sockets of its designated ESC unit.",
            "FLIGHT DECK DEPLOYMENT: Affix the APM 2.8 flight controller unit precisely over the geometric center of the top deck, using high-density vibration-damping gel pads to eliminate airframe vibration noise.",
            "PWM SIGNAL LINKING: Plug the three-wire servo signal leads from the ESC units into the Output Channel Banks (Channels 1 through 4) located on the flight controller.",
            "RECEIVER INTEGRATION: Route the signal channels from your multi-channel 2.4GHz RC radio receiver module into the input pins of the flight controller using standard servo link jumpers.",
            "DIRECTION CALIBRATION: Remove all blades. Hook the drone up to your desktop Mission Planner software via USB. Fire up the motors to check the spin direction, switching any two of the three-phase motor lines to reverse the spin if a motor turns the wrong way.",
            "PROPELLER SECURING: Mount the balanced 1045 CW and CCW props onto their matching motor shafts, and lock them down tightly using self-tightening aluminum spinner nuts."
        ]
    }
}

# ================= AI RESPONSES ================= #
ai_replies = [
    "Analyzing robotic architecture...",
    "Telemetry bridge activated...",
    "Scanning structural schematic matrix...",
    "Compiling hardware profiles...",
    "Advanced robotics core online..."
]

# ================= SYSTEM UTILITY FUNCTIONS ================= #
def show_time():
    now = datetime.datetime.now()
    current_time = now.strftime("%I:%M:%S %p")
    chat_area.insert(tk.END, f"\n[SYSTEM TIME]: {current_time}\n", "system_tag")
    chat_area.see(tk.END)

def clear_chat():
    chat_area.delete("1.0", tk.END)

def save_chat():
    data = chat_area.get("1.0", tk.END)
    with open("chat_history.txt", "w") as file:
        file.write(data)
    messagebox.showinfo("Saved", "Chat History Exported Successfully!")

# ================= CORE AI ENGINE & INTERACTIVE SIDEBAR ================= #
def chatbot_response(event=None):
    user_input = entry.get().strip().lower()
    if user_input == "":
        return

    chat_area.insert(tk.END, f"\nYou: {entry.get()}\n", "user_tag")

    # App Control Sequences
    if user_input in ["hello", "hi", "hey"]:
        response = "Greetings. Advanced Robotics Core Engine ready. Input a project profile name to extract technical blueprints."
        chat_area.insert(tk.END, "Assistant: " + response + "\n", "bot_tag")
        speak(response)
        entry.delete(0, tk.END)
        chat_area.see(tk.END)
        return

    if user_input == "exit":
        root.destroy()
        return

    # Connection and Wiring Analysis Module
    if "connection" in user_input or "wiring" in user_input:
        if "motor driver" in user_input and "arduino" in user_input:
            response = """🤖 AI CONNECTION MATRIX:
✔ Configuration Verified.

CRITICAL HARDWARE CHECKLIST:
• Motor driver should NOT draw from Arduino 5V line.
• Deploy an external high-drain battery for motors.
• Tie the Arduino GND and external power GND into a single Node (Common Ground).

AI Recommendation: Pair L298N driver with a dedicated 7.4V Li-ion pack.
"""
        elif "tx" in user_input and "rx" in user_input:
            response = """🤖 AI SERIAL COMMUNICATION LINK:
✔ Bus Mapping Complete.

PINOUT ARCHITECTURE:
• Module TX → MCU RX (Pin 0 / SoftwareSerial RX)
• Module RX → MCU TX via Voltage Divider (Pin 1 / SoftwareSerial TX)

CRITICAL WARNING: Disconnect VCC line from the wireless module while writing firmware over USB!
"""
        else:
            response = """⚠️ System mapping active. Please define your connection parameters clearly.

Please identify: Sensor Model, Controller Pins, or Driver Matrix.
"""
        chat_area.insert(tk.END, "Assistant: " + response + "\n", "bot_tag")
        speak("Connection analysis completed")
        entry.delete(0, tk.END)
        chat_area.see(tk.END)
        return

    # Project Matching Module with Fuzzy Logic Parser
    project_keys = list(projects.keys())
    matched_project = None
    for project in project_keys:
        if project in user_input:
            matched_project = project
            break
            
    if not matched_project:
        fuzzy_matches = difflib.get_close_matches(user_input, project_keys, n=1, cutoff=0.4)
        if fuzzy_matches:
            matched_project = fuzzy_matches[0]

    # Process and build layout response if matched asset exists
    if matched_project:
        data = projects[matched_project]
        
        # --- UPDATE POP-OUT HARDWARE BLUEPRINT PANEL (LEFT SIDEBAR) ---
        blueprint_area.config(state=tk.NORMAL)
        blueprint_area.delete("1.0", tk.END)
        
        bp_text = f"⚙️ SYSTEM BLUEPRINT: {matched_project.upper()}\n"
        bp_text += "="*45 + "\n\n"
        
        bp_text += "📦 GRANULAR COMPONENT BILL OF MATERIALS\n\n"
        bp_text += " [Microcontrollers & Core Logic]\n"
        for item in data["microcontrollers"]:
            bp_text += f"  ✔ {item}\n"
            
        bp_text += "\n [Sensors & Interface Modules]\n"
        for item in data["sensors_modules"]:
            bp_text += f"  ✔ {item}\n"
            
        bp_text += "\n [Actuators & High-Power Drivers]\n"
        for item in data["actuators_drivers"]:
            bp_text += f"  ✔ {item}\n"
            
        bp_text += "\n [Power Units & Mechanical Elements]\n"
        for item in data["power_mechanical"]:
            bp_text += f"  ✔ {item}\n"
            
        bp_text += "\n" + "="*45 + "\n"
        bp_text += "🛠️ COMPLETE STEP-BY-STEP MAKING PROCEDURE\n\n"
        for idx, step in enumerate(data["procedure"], 1):
            bp_text += f" {idx}. {step}\n\n"
            
        blueprint_area.insert(tk.END, bp_text)
        blueprint_area.config(state=tk.DISABLED)
        
        # --- UPDATE STANDARD CHAT LOG (RIGHT SIDEBAR) ---
        response = random.choice(ai_replies)
        response += f"\n\n📋 FULL BLUEPRINT LOADED FOR: {matched_project.upper()}"
        response += f"\n👉 Check the Left Blueprint Panel for the complete itemized component inventory and step-by-step build procedure!"
        
        error_keywords = ["error", "mistake", "problem", "issue", "wrong", "fail", "broken", "trouble", "fixing"]
        if any(kw in user_input for kw in error_keywords):
            response += "\n\n❖ IDENTIFIED PITFALLS & COMMON MISTAKES:\n"
            for item in data["mistakes"]:
                response += f"  ✖ {item}\n"
                
        response += "\n\n❖ OPTIMIZATION SUGGESTIONS:\n"
        for item in data["suggestions"]:
            response += f"  ➜ {item}\n"

        chat_area.insert(tk.END, "Assistant: " + response + "\n", "bot_tag")
        speak("Project architecture profile successfully loaded")
    else:
        response = """🔍 Query unmatched in active local firmwares.

SUPPORTED BLUEPRINT PROFILES:
• line follower robot       • obstacle avoiding robot
• bluetooth robot           • drone project
"""
        chat_area.insert(tk.END, "Assistant: " + response + "\n", "bot_tag")
        speak("Profile offline")

    entry.delete(0, tk.END)
    chat_area.see(tk.END)


# ================= CYBERPUNK SCI-FI THEME CONFIGURATION ================= #
BG_MAIN = "#0b0f19"        # Deep Space Void
BG_CARD = "#111827"        # Dark Obsidian Panel
CYAN_ACCENT = "#00f0ff"    # Laser Neon Cyan
TEXT_LIGHT = "#f3f4f6"     # Crisp Digital White
BUTTON_BLUE = "#1d4ed8"    # Industrial Blue
BUTTON_HOVER = "#2563eb"   # High Voltage Blue
DANGER_RED = "#ef4444"
SUCCESS_GREEN = "#10b981"
WARNING_ORANGE = "#f59e0b"

root = tk.Tk()
root.title("ADVANCED ROBOTICS AI ASSISTANT Terminal")
root.geometry("1280x800")
root.configure(bg=BG_MAIN)

style = ttk.Style()
style.theme_use('default')
style.configure('.', background=BG_MAIN, foreground=TEXT_LIGHT)

# Header Bar
header_frame = tk.Frame(root, bg=BG_MAIN)
header_frame.pack(fill=tk.X, pady=(20, 10), padx=30)

title_label = tk.Label(
    header_frame,
    text="⚡ ROBOTICS INTEL LABS ENGINE",
    font=("Consolas", 24, "bold"),
    bg=BG_MAIN,
    fg=CYAN_ACCENT
)
title_label.pack(side=tk.LEFT)

subtitle_label = tk.Label(
    header_frame,
    text="v4.0 Persistent Blueprint Panel Active",
    font=("Consolas", 11, "italic"),
    bg=BG_MAIN,
    fg="#4b5563"
)
subtitle_label.pack(side=tk.RIGHT, pady=(12, 0))

# Main Working Workspace Split Pane
workspace_frame = tk.Frame(root, bg=BG_MAIN)
workspace_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=5)

# LEFT SIDE: Persistent Blueprint Display Panel
blueprint_frame = tk.LabelFrame(
    workspace_frame, 
    text=" 🛠️ PERSISTENT HARDWARE BLUEPRINT & MAKING PROCEDURE ", 
    font=("Consolas", 11, "bold"),
    bg=BG_MAIN, 
    fg=CYAN_ACCENT, 
    labelanchor="nw"
)
blueprint_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

blueprint_area = scrolledtext.ScrolledText(
    blueprint_frame,
    font=("Consolas", 10),
    bg=BG_CARD,
    fg="#9ca3af",
    insertbackground="white",
    relief=tk.FLAT,
    borderwidth=0,
    highlightthickness=1,
    highlightbackground="#1f2937",
    highlightcolor=CYAN_ACCENT,
    padx=12,
    pady=12
)
blueprint_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
blueprint_area.insert(tk.END, "--- Waiting for User Query Engine Analysis ---")
blueprint_area.config(state=tk.DISABLED)

# RIGHT SIDE: Standard Interactive Monitor Chat Window
chat_frame = tk.LabelFrame(
    workspace_frame, 
    text=" 🤖 LIVE TELEMETRY LOG & DIAGNOSTIC INTERACTION ", 
    font=("Consolas", 11, "bold"),
    bg=BG_MAIN, 
    fg=CYAN_ACCENT, 
    labelanchor="nw"
)
chat_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0))

chat_area = scrolledtext.ScrolledText(
    chat_frame,
    font=("Consolas", 11),
    bg=BG_CARD,
    fg=TEXT_LIGHT,
    insertbackground="white",
    relief=tk.FLAT,
    borderwidth=0,
    highlightthickness=1,
    highlightbackground="#1f2937",
    highlightcolor=CYAN_ACCENT,
    padx=12,
    pady=12
)
chat_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

chat_area.tag_configure("user_tag", foreground=CYAN_ACCENT, font=("Consolas", 11, "bold"))
chat_area.tag_configure("bot_tag", foreground=TEXT_LIGHT)
chat_area.tag_configure("system_tag", foreground=WARNING_ORANGE, font=("Consolas", 10, "italic"))

# Ribbon Input Elements
input_frame = tk.Frame(root, bg=BG_MAIN)
input_frame.pack(fill=tk.X, padx=30, pady=15)

entry = tk.Entry(
    input_frame,
    font=("Consolas", 14),
    bg=BG_CARD,
    fg="white",
    insertbackground=CYAN_ACCENT,
    relief=tk.FLAT,
    borderwidth=0,
    highlightthickness=1,
    highlightbackground="#1f2937",
    highlightcolor=CYAN_ACCENT
)
entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, ipady=8, padx=(0, 10))
entry.bind("<Return>", chatbot_response)

# Hover-Animated Flat Button Generator
def create_modern_button(parent, text, bg_color, hover_color, fg_color, command):
    def on_enter(e): btn.config(bg=hover_color)
    def on_leave(e): btn.config(bg=bg_color)
    
    btn = tk.Button(
        parent, text=text, font=("Consolas", 11, "bold"),
        bg=bg_color, fg=fg_color, activebackground=hover_color, activeforeground=fg_color,
        relief=tk.FLAT, borderwidth=0, cursor="hand2", padx=20, command=command
    )
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

analyze_btn = create_modern_button(input_frame, "RUN CORE ANALYSIS", BUTTON_BLUE, BUTTON_HOVER, "white", chatbot_response)
analyze_btn.pack(side=tk.RIGHT, fill=tk.Y)

# Bottom Control Row
control_frame = tk.Frame(root, bg=BG_MAIN)
control_frame.pack(fill=tk.X, padx=30, pady=(0, 20))

clear_btn = create_modern_button(control_frame, "🧹 Wipe Console Logs", "#374151", "#4b5563", TEXT_LIGHT, clear_chat)
clear_btn.pack(side=tk.LEFT, padx=(0, 10))

save_btn = create_modern_button(control_frame, "💾 Export Data Matrix", SUCCESS_GREEN, "#059669", "white", save_chat)
save_btn.pack(side=tk.LEFT, padx=(0, 10))

time_btn = create_modern_button(control_frame, "⏱ Sync Clock Telemetry", WARNING_ORANGE, "#d97706", "white", show_time)
time_btn.pack(side=tk.LEFT)

# Init Boot Banner
welcome = """🤖 COGNITIVE HARDWARE CORE ONLINE...
============================================================
Welcome to your Integrated Robotics Development Suite.

Execution Instructions:
 ➜ Type 'line follower robot', 'drone project', 'bluetooth robot' 
   or 'obstacle avoiding robot' into the input field below.
 ➜ The system will instantly parse the workspace into components 
   and full making procedures on the left panel display!
============================================================
"""
chat_area.insert(tk.END, welcome)
chat_area.see(tk.END)

speak("System online.")
root.mainloop()