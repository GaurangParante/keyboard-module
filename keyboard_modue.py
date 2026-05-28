import keyboard
import time

# =====================================================================
# 1. keyboard.write() aur keyboard.wait()
# =====================================================================
print("1. Press 'space' to trigger the write function...")
# Program yahan ruk jayega jab tak tum 'space' nahi dabate
keyboard.wait('space') 
# Jaise hi space dabao ke, ye auto-type karega. 0.1s ka delay har character ke bich me hoga.
keyboard.write("\nHello Bhai! Kaise ho?\n", delay=0.1)


# =====================================================================
# 2. keyboard.press() aur keyboard.release()
# =====================================================================
print("\n2. Simulating Shift key press for UPPERCASE...")
time.sleep(2) # 2 second ka gap taaki tum kisi text editor par click kar sako

keyboard.press('shift')       # Shift key ko daba kar hold rakhega
keyboard.write('bhai')        # Ab jo bhi type hoga wo CAPITAL mein hoga
keyboard.release('shift')     # Shift key ko chhod dega


# =====================================================================
# 3. keyboard.send()
# =====================================================================
print("\n3. Sending individual keys and shortcuts...")
time.sleep(1)
keyboard.send('enter')        # Enter key press karega
keyboard.send('ctrl+a')       # Saara text select karne ka shortcut send karega


# =====================================================================
# 4. keyboard.add_abbreviation()
# =====================================================================
# Agar tum '@' likh kar 'space' dabaoge, toh ye use auto-replace kar dega
keyboard.add_abbreviation('@', 'bhai_email@example.com')
print("\n4. Abbreviation ' @ ' registered. Type '@' followed by 'space' anywhere to test.")


# =====================================================================
# 5. keyboard.add_hotkey()
# =====================================================================
# Jab bhi tum 'ctrl+alt+k' ek sath dabaoge, ye niche wala function run hoga
def my_shortcut():
    print("\n[Shortcut Triggered]: Ctrl+Alt+K was pressed!")

keyboard.add_hotkey('ctrl+alt+k', my_shortcut)
print("5. Hotkey 'ctrl+alt+k' registered. Press it anytime.")


# =====================================================================
# 6. keyboard.record() aur keyboard.play()
# =====================================================================
print("\n6. Recording started... Type anything. Press 'esc' to STOP recording.")
# Tum jo bhi type karoge ye record karega, jab tak 'esc' nahi dabate
recorded_keystrokes = keyboard.record(until='esc')

print("\nReplaying your recorded keys in 2 seconds...")
time.sleep(2)
# Jo record kiya tha, use double speed (speed_factor=2.0) se wapas play karega
keyboard.play(recorded_keystrokes, speed_factor=2.0)


# Program ko background mein chalta rakhne ke liye taaki hotkeys kaam karti rahein
print("\nScript is running in background. Press 'ctrl+c' in terminal to exit.")
keyboard.wait()                