// ESP32 receiver for Signal Sender.
// Prints each 0/1 sent from the Signal Sender page to the Serial Monitor (115200 baud).
// Set WIFI_NAME and WIFI_PASSWORD to the same 2.4 GHz Wi-Fi the computer running server.py uses.

#include <WiFi.h>
#include <WebServer.h>

const char* WIFI_NAME = "YOUR_WIFI";
const char* WIFI_PASSWORD = "YOUR_PASSWORD";

WebServer server(80);

void handleSignal() {
  if (server.header("X-Signal") != "1") {
    server.send(403, "text/plain", "missing header");
    return;
  }
  String value = server.arg("plain");  // the "0" or "1" from the computer
  if (value != "0" && value != "1") {
    server.send(400, "text/plain", "send 0 or 1");
    return;
  }
  Serial.print("Received: ");
  Serial.println(value);
  server.send(200, "text/plain", "ok");  // tells the computer it arrived
}

void setup() {
  Serial.begin(115200);
  WiFi.begin(WIFI_NAME, WIFI_PASSWORD);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();
  Serial.print("My IP address: ");
  Serial.println(WiFi.localIP());

  const char* headers[] = {"X-Signal"};
  server.collectHeaders(headers, 1);
  server.on("/signal", HTTP_POST, handleSignal);
  server.begin();
}

void loop() {
  server.handleClient();
}
