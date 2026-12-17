Property Quest V7.20 local candidate
Open index.html in a modern browser. All artwork is embedded. Local progress is separate from the live website's browser storage.

Source: amosajames/Property-quest main/index.html, byte-identical to https://amosajames.github.io/Property-quest/index.html?refresh=72020261202
Original SHA256 7ce16397be28f6bd1eb5ba334d1fa7679d64f12c0d6ff6dcdb44906394ca66a9
To apply to that original instead of using the included file: patch -p1 < PropertyQuest.patch
Rebuilt and compared byte for byte.

QA: Python Playwright with Chromium, 390 x 844 mobile emulation. Run python test.py with Playwright Chromium installed. To compare the original, save it as live.html and run python test.py baseline. The test uses the game's answer key and DOM button activation. It checks image decoding, alt text, width, unique image sources, identical regular and Review rewards, wrong-answer behavior and stored progress. It does not evaluate the correctness of educational content, physical taps, audio quality or Safari behavior.
