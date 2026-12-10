// Home calibration only - NOT part of the competition device (probes are banned in the device).
// DS18B20 waterproof probe: red -> 3V3, black -> GND, yellow -> GPIO4, 4.7k resistor yellow -> 3V3.
// Send 's' in Serial Monitor (115200) when the lamp turns on; prints temp every 10 s as CSV.
#include <OneWire.h>
#include <DallasTemperature.h>
const int PROBE_PIN = 4;
OneWire oneWire(PROBE_PIN);
DallasTemperature probe(&oneWire);
unsigned long t0 = 0;
bool running = false;
void setup() {
  Serial.begin(115200);
  probe.begin();
  probe.setResolution(12);
  Serial.println("send s to start, x to stop");
}
void loop() {
  if (Serial.available()) {
    char c = Serial.read();
    if (c == 's') { t0 = millis(); running = true; Serial.println("seconds,temp_C"); }
    if (c == 'x') running = false;
  }
  static unsigned long last = 0;
  if (millis() - last >= 10000) {
    last = millis();
    probe.requestTemperatures();
    float t = probe.getTempCByIndex(0);
    if (running) { Serial.print((millis() - t0) / 1000); Serial.print(','); }
    else Serial.print("idle,");
    Serial.println(t, 2);
  }
}
