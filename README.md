# Signal Sender

This is the your mac/window side only. Your friend handles all ESP32 firmware and hardware actions.

1. Extract the ZIP and open the SignalSender folder in VS Code. Open Terminal → New Terminal.
2. Run `bash start.sh`. You need Python 3.9+ and internet for the first dependency installation.
3. Enter the ESP32 IP from your friend, without http:// or a port. Your Mac must be able to reach it over Wi-Fi. If the board creates its own Wi-Fi, join it after installing dependencies.
4. Open http://127.0.0.1:8080 on your Mac. Confirm your friend is ready before pressing either button. Each click sends one command, including repeated presses.
5. Press Control+C in Terminal to stop. If port 8080 is busy, stop the old ServoDesk server first.

## Agreement with your friend

Your Mac sends HTTP POST to /signal on the board's port 80. The body is one plain ASCII digit, 0 or 1, with no newline. Headers include Content-Type: text/plain and X-Signal: 1. Return HTTP 200 to acknowledge receipt. The response body is ignored. Receipt does not confirm the physical task completed.

A timeout can happen after the ESP32 received a command. Check before sending again. There are no automatic retries. Use a trusted network. The header is not a password. This dashboard is available only on your Mac.

## Manual start

If you prefer individual commands, run these from the extracted folder.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 server.py
```
