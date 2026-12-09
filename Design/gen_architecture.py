#!/usr/bin/env python3
"""Generate the D-FACE i.MX93 architecture diagram (draw.io, 2 pages)."""
import sys
from xml.sax.saxutils import quoteattr

OUT = sys.argv[1]

# ---------- styles ----------
S_CONT = "rounded=1;arcSize=2;whiteSpace=wrap;html=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontSize=14;"
S_BOX = "rounded=1;arcSize=8;whiteSpace=wrap;html=1;fontSize=11;align=center;verticalAlign=middle;"
S_NOTE = "rounded=1;arcSize=3;whiteSpace=wrap;html=1;fontSize=11;align=left;verticalAlign=top;spacingLeft=8;spacingTop=4;"
C = {
    "conn": "fillColor=#f5f5f5;strokeColor=#666666;",
    "analog": "fillColor=#fff2cc;strokeColor=#d6b656;",
    "codec": "fillColor=#ffe6cc;strokeColor=#d79b00;",
    "soc": "fillColor=#f8fbff;strokeColor=#6c8ebf;strokeWidth=2;",
    "periph": "fillColor=#dae8fc;strokeColor=#6c8ebf;",
    "mem": "fillColor=#e1d5e7;strokeColor=#9673a6;",
    "rt": "fillColor=#f8cecc;strokeColor=#b85450;",
    "linux": "fillColor=#d5e8d4;strokeColor=#82b366;",
    "m33": "fillColor=#e6f7ff;strokeColor=#3399cc;",
    "rp": "fillColor=#fad9d5;strokeColor=#ae4132;",
    "panel": "fillColor=#eeeeee;strokeColor=#36393d;",
    "midi": "fillColor=#f0e0ff;strokeColor=#8e44ad;",
    "note": "fillColor=#ffffff;strokeColor=#999999;dashed=1;",
    "warn": "fillColor=#fff8e1;strokeColor=#e0a800;dashed=1;",
    "power": "fillColor=#fdecea;strokeColor=#c0392b;",
    "dsp": "fillColor=#dae8fc;strokeColor=#6c8ebf;",
    "nam": "fillColor=#f8cecc;strokeColor=#b85450;strokeWidth=2;",
    "fx": "fillColor=#d5e8d4;strokeColor=#82b366;",
    "mix": "fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;",
    "io": "fillColor=#e1d5e7;strokeColor=#9673a6;",
}
E_BASE = "edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;fontSize=10;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;"
E = {
    "sig": E_BASE + "strokeColor=#1f5fbf;strokeWidth=3;",
    "sig2": E_BASE + "strokeColor=#1f5fbf;strokeWidth=3;startArrow=block;startFill=1;",
    "dig": E_BASE + "strokeColor=#2e8b57;strokeWidth=2;",
    "dig2": E_BASE + "strokeColor=#2e8b57;strokeWidth=2;startArrow=block;startFill=1;",
    "clk": E_BASE + "strokeColor=#e67e00;strokeWidth=2;dashed=1;",
    "ctl": E_BASE + "strokeColor=#777777;strokeWidth=1;dashed=1;",
    "ctl2": E_BASE + "strokeColor=#777777;strokeWidth=1;dashed=1;startArrow=block;startFill=1;",
    "midi": E_BASE + "strokeColor=#8e44ad;strokeWidth=2;",
    "midi2": E_BASE + "strokeColor=#8e44ad;strokeWidth=2;startArrow=block;startFill=1;",
    "pwr": E_BASE + "strokeColor=#c0392b;strokeWidth=3;",
    "pwr2": E_BASE + "strokeColor=#c0392b;strokeWidth=3;startArrow=block;startFill=1;",
}


class Page:
    def __init__(self, name, pid, w, h):
        self.name, self.pid, self.w, self.h = name, pid, w, h
        self.cells = []

    def v(self, cid, label, x, y, w, h, style):
        self.cells.append(
            f'<mxCell id="{cid}" value={quoteattr(label)} style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def box(self, cid, label, x, y, w, h, kind):
        self.v(cid, label, x, y, w, h, S_BOX + C[kind])

    def cont(self, cid, label, x, y, w, h, kind):
        self.v(cid, label, x, y, w, h, S_CONT + C[kind])

    def note(self, cid, label, x, y, w, h, kind="note"):
        self.v(cid, label, x, y, w, h, S_NOTE + C[kind])

    def text(self, cid, label, x, y, w, h, size=12, bold=False):
        st = f"text;html=1;whiteSpace=wrap;align=left;verticalAlign=top;fontSize={size};" + ("fontStyle=1;" if bold else "")
        self.v(cid, label, x, y, w, h, st)

    def e(self, cid, src, tgt, label, kind, extra="", pts=None):
        pa = ""
        if pts:
            pa = '<Array as="points">' + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + '</Array>'
        self.cells.append(
            f'<mxCell id="{cid}" value={quoteattr(label)} style="{E[kind]}{extra}" edge="1" parent="1" source="{src}" target="{tgt}">'
            f'<mxGeometry relative="1" as="geometry">{pa}</mxGeometry></mxCell>')

    def xml(self):
        body = "\n".join(self.cells)
        return (f'<diagram name={quoteattr(self.name)} id="{self.pid}"><mxGraphModel dx="1600" dy="1000" grid="1" gridSize="10" '
                f'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.w}" '
                f'pageHeight="{self.h}" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>\n{body}\n'
                f'</root></mxGraphModel></diagram>')


def legend(p, x, y):
    p.note("leg", "<b>Jelmagyarázat</b>", x, y, 330, 230)
    items = [("sig", "Audió (TDM / I2S / analóg)"), ("dig", "Adat / DMA / USB / hálózat"),
             ("midi", "MIDI"), ("clk", "Órajel (MCLK / BCLK / FS)"), ("ctl", "Vezérlés (I2C / SPI / GPIO / RPMsg)"), ("pwr", "Táp / akku")]
    for i, (k, t) in enumerate(items):
        yy = y + 40 + i * 30
        p.v(f"leg_a{i}", "", x + 15, yy, 1, 1, "text;")
        p.v(f"leg_b{i}", "", x + 95, yy, 1, 1, "text;")
        p.e(f"leg_e{i}", f"leg_a{i}", f"leg_b{i}", "", k)
        p.text(f"leg_t{i}", t, x + 105, yy - 9, 220, 20, 11)


# =====================================================================
# Page 1: hardware & signal path
# =====================================================================
p = Page("1 – Hardver és jelút", "hw", 2400, 1600)
p.text("title", "D-FACE · i.MX93 (MYIR MYC-LMX9X) architektúra – hardver és jelút", 20, 15, 1400, 30, 22, True)
p.text("sub", "Minden mostani funkció + MIDI DIN/USB · egyetlen órajeltartomány · DMA → DDR → mmap, memória-memória másolás nélkül · "
              "RT audio engine dedikált A55 magon · front panel az M33-on", 20, 48, 1800, 20, 12)

# --- inputs / connectors (col A) ---
p.box("c_in", "<b>IN1 – IN4</b><br>4× combo XLR / TRS<br>(mic · line · hangszer)", 20, 130, 200, 80, "conn")
p.box("c_midi_in", "<b>MIDI IN</b><br>DIN-5 / TRS-A", 20, 690, 200, 60, "conn")
p.box("c_midi_out", "<b>MIDI OUT / THRU</b><br>DIN-5 / TRS-A", 20, 790, 200, 60, "conn")
p.box("c_usb", "<b>USB-C</b> (device)<br>a számítógép felé", 20, 900, 200, 60, "conn")
p.box("c_eth", "<b>RJ45</b> 1 GbE<br>AES67 / RAVENNA / NMOS", 20, 1000, 200, 60, "conn")
p.box("c_sd", "<b>SD kártya</b> (felvétel)<br>UHS-I, U3 / V30, exFAT", 20, 580, 200, 60, "conn")
p.box("c_m2", "<b>M.2 E-key foglalat</b> (opcionális)<br>Wi-Fi + BT / BLE MIDI modul", 20, 500, 200, 60, "conn")
p.box("c_usbh", "<b>USB-A host</b> (USB2)<br>MIDI kontrollerek", 20, 1180, 200, 50, "conn")
p.box("c_fs", "<b>FS1 / FS2 + EXP</b><br>footswitch és expression pedál<br>2× TRS, automatikus felismerés", 20, 1090, 220, 70, "conn")
p.box("rtc", "<b>RTC</b> (pl. PCF85063A)<br>gombelem / supercap, I2C", 600, 1090, 240, 50, "periph")

# --- input board (col B) ---
p.cont("ib", "Bemeneti panel – 4 csatorna", 260, 100, 300, 420, "analog")
p.box("pre", "<b>4× mic előerősítő</b><br>PAD relé · +48 V fantom (csatornánként)", 280, 140, 260, 70, "analog")
p.box("hiz", "<b>4× Hi-Z puffer</b><br>1 MΩ, JFET op-amp", 280, 230, 260, 60, "analog")
p.box("njw", "<b>2× NJW1195A</b> (4 csatorna)<br>forrásválasztó + gain<br>−95 … +31,5 dB, 0,5 dB lépés", 280, 320, 260, 80, "analog")
p.box("opto", "<b>MIDI interfész</b><br>IN: optocsatoló (H11L1 / 6N138)<br>OUT/THRU: 3,3 V meghajtó", 260, 700, 300, 140, "midi")

# --- codec (col C) ---
p.box("adc", "<b>TLV320ADC5140</b> ADC<br>4 csatorna, <b>TDM4</b> target<br>ch1–4 = IN1–IN4", 600, 140, 260, 90, "codec")
p.box("clk", "<b>Si5351A</b> media clock<br>12,288 / 24,576 MHz<br>PTP-vel hangolva (I2C)", 680, 285, 180, 75, "codec")

# --- i.MX93 SoM ---
p.cont("soc", "NXP i.MX93 – MYIR MYC-LMX9X SoM", 900, 90, 860, 1155, "soc")
p.box("sai1", "<b>SAI1</b> (TDM master, 3,3 V)<br>RXD0: 4 ch ← ADC<br>TXD0: 8 ch → DAC · MCLK be: A31", 920, 140, 190, 90, "periph")
p.box("sai3", "<b>SAI3</b> (TDM master, 3,3 V)<br>TXD0: 8 ch → AES3 (RP2354)<br>GPIO2_IO16/17/21/26", 920, 260, 190, 70, "periph")
p.box("usdhc", "<b>uSDHC2</b><br>SD 4 bit, UHS-I (ADMA)", 920, 580, 190, 60, "periph")
p.box("sdio3", "<b>uSDHC3</b> (SD3, 1,8 V) + <b>LPUART5</b><br>Wi-Fi (SDIO) · BT (UART, RTS/CTS)", 920, 500, 190, 60, "periph")
p.box("uart", "<b>LPUART7</b><br>31 250 Bd (MIDI)", 920, 700, 190, 60, "periph")
p.box("usb", "<b>USB1</b> (gadget): UAC2 8×8<br>+ CDC-ACM + USB-MIDI<br><b>USB2</b> (host): MIDI kontroller", 920, 880, 190, 80, "periph")
p.box("enet", "<b>ENET_QOS</b> 1 GbE<br>HW időbélyeg, TSN", 920, 990, 190, 60, "periph")
p.box("edma", "<b>eDMA</b><br>SAI FIFO ↔ DDR ring<br>CPU nélkül", 1140, 140, 170, 90, "periph")
p.box("ddr", "<b>LPDDR4</b> – közös pufferek<br>• ALSA DMA ringek (SAI1/SAI3/UAC2) → <b>mmap</b><br>"
             "• engine float pufferek: in-place, előre foglalva<br>• RPMsg osztott memória (M33)", 1340, 140, 400, 90, "mem")
p.box("rt", "<b>Cortex-A55 core 1 – RT AUDIO ENGINE</b> (isolcpus · nohz_full · SCHED_FIFO · mlockall)<br>"
            "mmap-elt ringeket közvetlenül olvas/ír · DSP → <b>NAM</b> → DSP → effekt → DSP → keverő<br>"
            "periódus 32/64 minta @ 48 kHz · NEON · nincs malloc/lock/syscall a ciklusban (részletek: 2. oldal)",
       1180, 270, 560, 110, "rt")
p.box("lx", "<b>Cortex-A55 core 0 – Linux (PREEMPT_RT)</b><br>"
            "• USB gadget (configfs): f_uac2 aszinkron feedbackkel, f_acm (Web Serial), f_midi<br>"
            "• linuxptp (ptp4l + phc2sys) → Si5351 szervó · AES67 RX/TX · avahi mDNS · NMOS<br>"
            "• MIDI: snd-serial-generic (serdev) vagy userspace híd → ALSA seq → engine<br>"
            "• vezérlő daemon: beállítások, presetek, NAM/IR betöltés, webes UI (HTTP + Web Serial)<br>"
            "• remoteproc/RPMsg az M33 felé · RP2354 flashelés SWD-n (OpenOCD) · RAUC A/B frissítés<br>"
            "• <b>recorder</b>: író szál, rec ring → O_DIRECT nagy blokkokban → RF64/BWF az SD-re",
       1180, 450, 560, 150, "linux")
p.box("m33", "<b>Cortex-M33 – front panel RTOS</b> (korai boot, Linux nélkül is él)<br>"
             "ui.c port · ST7789 LPSPI+eDMA · WS2812 FlexIO · enkóder · relék · NJW1195<br>"
             "kimeneti némítás boot / hiba esetén · mérőértékek RPMsg-n a Linuxtól<br>"
             "<b>tápmenedzsment</b>: akku %, töltés, bekapcsoló gomb, rendezett leállás<br>"
             "footswitch / expression → MIDI mapper · <b>engine watchdog</b> (heartbeat → némító relék)",
       1180, 900, 560, 100, "m33")
p.box("lpspi", "<b>LPSPI7</b> + eDMA", 920, 1080, 190, 40, "periph")
p.box("flexio", "<b>FlexIO1</b> [10, 11, 13] (WS2812)", 920, 1130, 190, 40, "periph")
p.box("gpio", "<b>GPIO / LPI2C3 / ADC</b><br>enkóder, NJW · 2× PCA9555 (relék)", 920, 1180, 190, 50, "periph")
p.box("emmc", "<b>eMMC</b><br>rootfs A/B · NAM modellek · IR-ek · presetek", 1340, 1040, 400, 60, "mem")

# --- right side: RP2354 / DAC / outputs / front panel ---
p.box("rp", "<b>RP2354</b> – AES3 enkóder<br>PIO: 4× AES3 biphase (8 ch)<br>TDM8 target a SAI3-ról<br>(nincs DSP, csak I/O)", 1800, 240, 260, 100, "rp")
p.box("dac", "<b>PCM3168A</b> DAC<br>8 csatorna, <b>TDM8</b>", 1800, 120, 260, 70, "codec")
p.box("hp", "<b>Fejhallgató erősítő</b> + némító relé", 2100, 370, 260, 45, "analog")
p.box("reamp", "<b>Re-amp OUT</b> (DAC ch7)<br>trafós, Hi-Z szint, ground lift", 2100, 425, 260, 55, "conn")
p.box("xlr", "<b>XLR OUT 1–4</b><br>relé: analóg (4 ch) ⇄ AES3 (8 ch)<br>+ némító relék (be/ki, watchdog)", 2100, 160, 260, 80, "conn")
p.cont("fp", "Front panel", 1800, 880, 560, 300, "panel")
p.box("lcd", "<b>ST7789V2</b> 1,69\" 240×280", 1820, 920, 250, 50, "panel")
p.box("leds", "<b>WS2812</b> 3 × 36 LED<br>VU / vizualizer", 1820, 990, 250, 60, "panel")
p.box("enc", "<b>Enkóder + gombok</b>", 1820, 1070, 250, 40, "panel")
p.box("pbtn", "<b>Bekapcsoló gomb</b> + akku LED<br>(M33 GPIO, always-on)", 2090, 1000, 200, 50, "panel")
# --- power ---
p.cont("pw", "Táp és akku", 1790, 490, 560, 370, "power")
p.box("pd", "<b>USB-C PD</b> táp bemenet<br>PD sink, 9–20 V", 1810, 530, 200, 60, "power")
p.box("chg", "<b>2S töltő</b>, NVDC power path<br>(pl. TI BQ25792)<br>IN1: PD · IN2: data USB-C 5 V", 2090, 530, 240, 80, "power")
p.box("gauge", "<b>Védelem + fuel gauge</b><br>2S balansz, SoC %<br>(pl. TI BQ40Z50)", 1810, 650, 200, 70, "power")
p.box("pack", "<b>Akku</b>: 2S2P Li-ion 18650<br>7,2 V · ~49 Wh · NTC", 2090, 650, 240, 60, "power")
p.box("rails", "<b>Tápágak VSYS-ről</b>: buck 5 V (SoM, USB, LED) · 3,3 V · ±5 V analóg (buck + LDO / LC szűrés)<br>"
                "48 V boost (fantom, csak ha kell) · kapcsolási frekvencia az audiósávon kívül, szinkronizálva", 1810, 760, 520, 80, "power")
p.box("rel", "<b>Relék</b><br>4× PAD · 4× 48 V · kimenet választó", 2090, 920, 250, 60, "panel")

# --- edges: audio ---
p.e("e1", "c_in", "pre", "mic", "sig")
p.e("e2", "c_in", "hiz", "Hi-Z / line", "sig", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;")
p.e("e3", "pre", "njw", "", "sig", "exitX=1;exitY=0.5;entryX=1;entryY=0.3;")
p.e("e4", "hiz", "njw", "", "sig")
p.e("e5", "njw", "adc", "4 ch diff.", "sig", "exitX=1;exitY=0.5;entryX=0.15;entryY=1;", [(639, 360)])
p.e("e6", "adc", "sai1", "TDM4 (SDOUT)", "sig", "exitX=1;exitY=0.4;entryX=0;entryY=0.4;")
p.e("e7", "sai1", "edma", "FIFO", "dig2")
p.e("e8", "edma", "ddr", "DMA", "dig2")
p.e("e9", "ddr", "rt", "mmap (zero-copy)", "dig2", "exitX=0.25;exitY=1;entryX=0.4;entryY=0;")
p.e("e10", "sai1", "dac", "TDM8 (DIN1)", "sig", "exitX=0.5;exitY=0;entryX=0;entryY=0.43;", [(1015, 118), (1770, 118), (1770, 150)])
p.e("e11", "sai3", "rp", "TDM8 (SAI3 TX)", "sig", "exitX=0.5;exitY=1;entryX=0;entryY=0.5;", [(1015, 395), (1775, 395), (1775, 290)])
p.e("e12", "dac", "xlr", "analóg 4 ch", "sig")
p.e("e13", "dac", "hp", "HP L/R", "sig", "exitX=1;exitY=0.8;entryX=0;entryY=0.5;", [(2075, 176), (2075, 392)])
p.e("e21", "dac", "reamp", "ch7", "sig", "exitX=1;exitY=0.95;entryX=0;entryY=0.5;", [(2087, 186), (2087, 452)])
p.e("w1", "c_m2", "sdio3", "SDIO + UART", "dig2")
p.e("w2", "sdio3", "lx", "Wi-Fi / BLE", "dig2", "exitX=1;exitY=0.25;entryX=0;entryY=0.35;", [(1172, 515), (1172, 502)])
p.e("u2", "c_usbh", "usb", "USB2", "dig2", "exitX=1;exitY=0.5;entryX=0.5;entryY=1;", [(250, 1205), (250, 975), (1015, 975)])
p.e("f1", "c_fs", "gpio", "GPIO + ADC", "ctl", "exitX=1;exitY=0.5;entryX=0;entryY=0.85;", [(560, 1125), (560, 1222)])
p.e("f2", "rtc", "gpio", "I2C", "ctl2", "exitX=1;exitY=0.5;entryX=0;entryY=0.6;", [(870, 1115), (870, 1210)])
p.e("e14", "rp", "xlr", "4× AES3", "sig", "exitX=1;exitY=0.3;entryX=0.5;entryY=1;")
p.e("e15", "c_usb", "usb", "USB 2.0 HS", "dig2")
p.e("e16", "usb", "ddr", "UAC2 ring (mmap)", "dig2", "exitX=1;exitY=0.25;entryX=0.9;entryY=1;", [(1165, 900), (1165, 250), (1700, 250)])
p.e("e17", "c_eth", "enet", "", "dig2")
p.e("e19", "c_sd", "usdhc", "", "dig2")
p.e("e20", "usdhc", "lx", "rec írás (ADMA)", "dig2", "exitX=1;exitY=0.25;entryX=0;entryY=0.967;")
p.e("e18", "enet", "lx", "AES67 RTP, PTP", "dig2", "exitX=1;exitY=0.3;entryX=0;entryY=0.75;", [(1120, 1008), (1120, 562)])
# --- MIDI ---
p.e("m1", "c_midi_in", "opto", "", "midi")
p.e("m2", "opto", "uart", "RX / TX", "midi2", "exitX=1;exitY=0.35;entryX=0;entryY=0.5;")
p.e("m3", "opto", "c_midi_out", "TX / THRU", "midi", "exitX=0.3;exitY=1;entryX=1;entryY=0.5;")
p.e("m4", "uart", "lx", "rawmidi", "midi2", "exitX=1;exitY=0.5;entryX=0;entryY=0.45;", [(1135, 730), (1135, 517)])
p.e("m5", "usb", "lx", "f_midi", "midi2", "exitX=1;exitY=0.75;entryX=0;entryY=0.6;", [(1150, 940), (1150, 540)])
p.e("m6", "lx", "rt", "MIDI + param queue", "midi", "exitX=0.5;exitY=0;entryX=0.5;entryY=1;")
# --- clock ---
p.e("k1", "clk", "sai1", "MCLK", "clk", "exitX=1;exitY=0.3;entryX=0.3;entryY=1;", [(885, 307), (885, 245), (977, 245)])
p.e("k2", "clk", "dac", "SCKI", "clk", "exitX=1;exitY=0.85;entryX=0;entryY=0.8;", [(890, 349), (890, 425), (1785, 425), (1785, 176)])
p.e("k3", "clk", "rp", "XIN", "clk", "exitX=1;exitY=0.6;entryX=0.12;entryY=1;", [(880, 330), (880, 410), (1831, 410)])
p.e("k4", "sai1", "adc", "BCLK/FS", "clk", "exitX=0;exitY=0.85;entryX=1;entryY=0.85;")
p.e("k5", "lx", "clk", "I2C trim (PTP szervó)", "ctl", "exitX=0;exitY=0.2;entryX=0.5;entryY=1;", [(770, 480)])
# --- control ---
p.e("c1", "lx", "m33", "RPMsg (MU + osztott mem.)", "ctl2", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
p.e("c2", "m33", "lpspi", "", "ctl", "exitX=0;exitY=0.7;entryX=1;entryY=0.5;", [(1160, 970), (1160, 1100)])
p.e("c3", "m33", "flexio", "", "ctl", "exitX=0.1;exitY=1;entryX=1;entryY=0.5;", [(1236, 1150)])
p.e("c4", "m33", "gpio", "", "ctl2", "exitX=0.2;exitY=1;entryX=1;entryY=0.5;", [(1292, 1205)])
p.e("c5", "lpspi", "lcd", "SPI", "ctl", "exitX=0;exitY=0.5;entryX=0;entryY=0.5;", [(913, 1100), (913, 1258), (1768, 1258), (1768, 945)])
p.e("c6", "flexio", "leds", "3 lánc", "ctl", "exitX=0;exitY=0.5;entryX=0;entryY=0.5;", [(906, 1150), (906, 1266), (1776, 1266), (1776, 1020)])
p.e("c7", "enc", "gpio", "", "ctl", "exitX=0.5;exitY=1;entryX=0.5;entryY=1;", [(1945, 1276), (1015, 1276)])
p.e("c8", "gpio", "rel", "", "ctl", "exitX=0.75;exitY=1;entryX=0.95;entryY=1;", [(1062, 1286), (2327, 1286)])
p.e("c9", "gpio", "njw", "3-wire, 2 chip (ADR0)", "ctl", "exitX=0;exitY=0.3;entryX=0.65;entryY=1;", [(580, 1195), (580, 420), (449, 420)])
p.e("c10", "lx", "rp", "SWD + reset", "ctl", "exitX=1;exitY=0.15;entryX=0.45;entryY=1;", [(1917, 472)])
p.e("c11", "lx", "emmc", "", "ctl", "exitX=0.85;exitY=1;entryX=0.5;entryY=0;")
p.e("p1", "pd", "chg", "", "pwr")
p.e("p2", "chg", "pack", "", "pwr2")
p.e("p3", "pack", "gauge", "sense", "ctl")
p.e("p4", "chg", "rails", "VSYS", "pwr", "exitX=1;exitY=0.5;entryX=1;entryY=0.5;", [(2342, 570), (2342, 800)])
p.e("p5", "rails", "soc", "5 V", "pwr", "exitX=0;exitY=0.5;entryX=1;entryY=0.615;")
p.e("p6", "gauge", "m33", "I2C", "ctl2", "exitX=0;exitY=0.5;entryX=1;entryY=0.3;", [(1775, 685), (1775, 930)])

# --- notes ---
p.note("zc", "<b>Zero-copy jelút – szabályok</b><br>"
             "1. SAI ↔ DDR: eDMA ír/olvas közvetlenül az ALSA ringbe; az engine <b>mmap</b>-pel (snd_pcm_mmap_begin/commit) "
             "a <i>hw:</i> eszközt éri el – nincs plug, dmix, JACK vagy PipeWire a jelútban.<br>"
             "2. Egy órajeltartomány: a Si5351 hajt mindent (SAI1/SAI3 MCLK, DAC SCKI, RP XIN); az ADC BCLK-ból jár. "
             "Az SAI1 RX/TX és az SAI3 TX szinkron indul (link) → nincs SRC és nincs puffer-csúszás.<br>"
             "3. USB: f_uac2 <b>aszinkron feedback</b> – a host igazodik a mi órajelünkhöz, nincs SRC. "
             "A gadget ringet is mmap-pel éri el az engine.<br>"
             "4. Formátumkonverzió (int32 ↔ float) egyszer, a bemeneti és kimeneti fokozatba olvasztva; köztes másolat nincs.<br>"
             "5. AES67: a socket → engine egy másolat elkerülhetetlen (kernel hálózati stack); PTP HW időbélyeggel, "
             "a Si5351 a PTP-hez hangolva.<br>"
             "6. Az RT magot csak redukált adat hagyja el (mérők, RTA): lock-free SPSC ring → core 0 → RPMsg → M33.",
       20, 1310, 860, 260)
p.note("todo", "<b>Ellenőrizendő</b> (lábkiosztás: Design/MYC-LMX9X-pin-allocation.md)<br>"
               "✓ SAI1 1 TX + 1 RX lane (3,3 V), SAI3 TX, uSDHC2/3, 4× ADC, USB1 + USB2 – a modulon kivezetve<br>"
               "✓ BSP 6.12.49: f_uac2, f_midi, ACM be; tlv320adcx140 és serial-generic a forrásban megvan<br>"
               "• Kernel config: PREEMPT_RT, CPU_ISOLATION, NO_HZ_FULL, TLV320ADCX140, SERIAL_GENERIC, PCF85063<br>"
               "• SAI1/SAI3 MCLK bemenetként (RM); TDM8 @ 96 kHz (24,576 MHz BCLK)<br>"
               "• GPIO2 bank megosztása M33 és Linux között (RDC), vagy a Linux lábak más bankra<br>"
               "• 2× NJW1195A közös 3-wire buszon: ADR0 címzés (adatlap)<br>"
               "• M33 korai boot a flash.bin-ből, kijelző Linux nélkül<br>"
               "• Wi-Fi/BT modul driver a BSP-ben (pl. NXP IW612)<br>"
               "• Teljes áramfelvétel akkuról (modul: 0,7–1,25 W MYIR szerint, NAM nélkül)<br>"
               "• NAM benchmark: nano / feather / lite / A2 egy A55 magon (1,7 GHz)",
       900, 1310, 520, 180, "warn")
legend(p, 1450, 1310)
p.note("pwn", "<b>Akku és tápmenedzsment</b><br>• Az M33 kezeli (always-on): akku %, töltés állapota a kijelzőn, bekapcsoló gomb.<br>• Alacsony töltöttségnél figyelmeztet; a küszöbnél RPMsg-n leállítja a felvételt (az SD fájl lezárva), majd Linux shutdown, végül táp ki.<br>• Akku módban: WS2812 fényerő-limit, ENET PHY ki, ha nincs link, fantom csak a bekapcsolt csatornákon, CPU frekvencia-skálázás, ha a NAM nem fut.<br>• Becslés: 5–8 W (SoM 1,5–2,5 W, analóg + 4× fantom kb. 3 W, LED és kijelző kb. 1 W) → 49 Wh-ból kb. 6–9 óra; mérendő.<br>• Zaj: töltés közben is mérni a mic bemenetek zajpadlóját. Biztonság: NTC, JEITA töltés, cellavédelem, biztosíték; &lt;100 Wh (repülőn vihető).", 1800, 1310, 560, 240, "power")

# =====================================================================
# Page 2: software audio engine
# =====================================================================
q = Page("2 – Audio engine (A55 core 1)", "sw", 2400, 1500)
q.text("t2", "RT audio engine – DSP → NAM → DSP → effekt → DSP → keverő (egy process, egy szál, in-place pufferek)", 20, 15, 1800, 30, 20, True)
q.text("s2", "Minden fokozat ugyanazokon az előre foglalt, 64 bájtra igazított float puffereken dolgozik. A periódus elején mmap-ből olvas, "
             "a végén mmap-be ír. Sorrend és routing: preset gráf, futás közben csak pointer-csere.", 20, 50, 1900, 20, 12)

# sources
q.cont("src", "Források (mmap)", 20, 100, 230, 520, "io")
q.box("s_sai", "<b>SAI1 RX</b><br>IN1…IN4 (int32)", 35, 140, 200, 60, "io")
q.box("s_usb", "<b>USB playback</b><br>8 ch a hostról<br>(DAW visszajátszás, re-amp)", 35, 230, 200, 80, "io")
q.box("s_aes", "<b>AES67 RX</b><br>8 ch (RTP)", 35, 340, 200, 60, "io")
q.box("ingest", "<b>Ingest</b><br>int32 → float<br>+ trim + DC/HPF<br>(egy menet)", 35, 440, 200, 90, "dsp")

# guitar lane
q.cont("lane_g", "Hangszer sáv (IN1–IN4 Hi-Z, vagy USB re-amp) – csatornánként 1 példány", 290, 100, 1220, 230, "note")
q.box("g_dsp1", "<b>DSP 1 – előfokozat</b><br>noise gate · HPF<br>boost / tight · pre-EQ", 310, 150, 200, 110, "dsp")
q.box("g_nam", "<b>NAM</b><br>WaveNet nano / feather / lite / A2<br>vagy AIDA-X (LSTM)<br>NEON · 48 kHz · TONE3000 modellek",
      550, 150, 240, 110, "nam")
q.box("g_dsp2", "<b>DSP 2 – kabinet</b><br>IR konvolúció<br>(uniform particionált FFT)<br>post-EQ", 830, 150, 200, 110, "dsp")
q.box("g_fx", "<b>Effekt slotok</b><br>mod · delay · reverb<br>(belső C API, később LV2 host)", 1070, 150, 200, 110, "fx")
q.box("g_di", "Dry DI tap (felvétel re-amphez)", 1070, 275, 200, 45, "io")

# mic lane
q.cont("lane_m", "Mic / line sáv – csatornánként (IN1–IN4)", 290, 360, 1220, 130, "note")
q.box("m_dsp", "<b>DSP – csatorna</b><br>HPF · gate · kompresszor · EQ", 310, 400, 300, 70, "dsp")

# mixer
q.box("mix", "<b>DSP 3 – keverő / mátrix</b><br>routing (bemenetek, USB, AES67, effekt visszatérők)<br>"
             "buszok: XLR 1–4 · HP · AES 1–8 · USB rec 8 · AES67 TX 8<br>direct monitor (1 periódus)<br>"
             "preset/MIDI vezérelt jelenetek", 1560, 100, 300, 390, "mix")

# output stage
q.box("outdsp", "<b>Kimeneti DSP</b><br>PEQ presetek · kimeneti szűrők<br>hangerő · limiter<br>float → int32 (egy menet)", 1900, 100, 230, 150, "dsp")
q.cont("dst", "Célok (mmap)", 2160, 100, 220, 520, "io")
q.box("d_dac", "<b>SAI1 TX</b> → DAC<br>XLR analóg · HP · re-amp", 2170, 140, 200, 60, "io")
q.box("d_aes", "<b>SAI3 TX</b> → RP2354<br>4× AES3", 2170, 230, 200, 60, "io")
q.box("d_usb", "<b>USB capture</b><br>8 ch a hostnak<br>(feldolgozott + DI)", 2170, 320, 200, 70, "io")
q.box("d_aes67", "<b>AES67 TX</b> 8 ch", 2170, 420, 200, 50, "io")

# edges page 2
q.e("q1", "s_sai", "ingest", "", "sig", "exitX=1;exitY=0.5;entryX=1;entryY=0.2;")
q.e("q2", "s_usb", "ingest", "", "sig", "exitX=0;exitY=0.5;entryX=0;entryY=0.3;")
q.e("q3", "s_aes", "ingest", "", "sig")
q.e("q4", "ingest", "g_dsp1", "", "sig", "exitX=1;exitY=0.3;entryX=0;entryY=0.5;")
q.e("q5", "ingest", "m_dsp", "", "sig", "exitX=1;exitY=0.6;entryX=0;entryY=0.5;")
q.e("q6", "g_dsp1", "g_nam", "", "sig")
q.e("q7", "g_nam", "g_dsp2", "", "sig")
q.e("q8", "g_dsp2", "g_fx", "", "sig")
q.e("q9", "g_fx", "mix", "", "sig", "exitX=1;exitY=0.5;entryX=0;entryY=0.27;")
q.e("q10", "g_dsp1", "g_di", "DI", "sig", "exitX=0.8;exitY=1;entryX=0;entryY=0.5;dashed=1;", [(470, 297)])
q.e("q11", "g_di", "mix", "", "sig", "exitX=1;exitY=0.5;entryX=0;entryY=0.5;dashed=1;")
q.e("q12", "m_dsp", "mix", "", "sig", "exitX=1;exitY=0.5;entryX=0;entryY=0.75;")
q.e("q13", "ingest", "mix", "USB / AES67 / direct", "sig", "exitX=0.5;exitY=1;entryX=0.3;entryY=1;")
q.e("q14", "mix", "outdsp", "", "sig", "exitX=1;exitY=0.2;entryX=0;entryY=0.5;")
q.e("q15", "outdsp", "d_dac", "", "sig", "exitX=1;exitY=0.25;entryX=0;entryY=0.5;")
q.e("q16", "outdsp", "d_aes", "", "sig", "exitX=1;exitY=0.6;entryX=0;entryY=0.5;")
q.e("q17", "mix", "d_usb", "", "sig", "exitX=1;exitY=0.6;entryX=0;entryY=0.5;")
q.e("q18", "mix", "d_aes67", "", "sig", "exitX=1;exitY=0.85;entryX=0;entryY=0.5;")

# side: analysis, control, loader
q.box("ana", "<b>Analízis tapek</b> (csak olvasnak)<br>peak / RMS · RTA · LUFS · <b>hangoló</b> (pitch)<br>→ lock-free SPSC ring", 1560, 540, 300, 80, "dsp")
q.box("core0", "<b>core 0 (Linux)</b><br>vezérlő daemon · web UI · RPMsg → M33 (kijelző, LED-ek)", 1560, 680, 300, 80, "linux")
q.box("rec", "<b>Recorder tap</b><br>rec busz (pl. 4 DI + 4 NAM után + mix)<br>float → int24, egy menet<br>→ rec ring (DDR, 256 MB, SPSC)", 1890, 520, 240, 100, "io")
q.box("sdw", "<b>SD író</b> (core 0 szál)<br>4 MB-os O_DIRECT blokkok<br>RF64/BWF, előfoglalt fájl<br>→ SD kártya", 1890, 670, 240, 100, "linux")
q.box("par", "<b>Paramétertár</b><br>atomikus, kettős puffer<br>simítás (zipper-mentes)", 310, 560, 240, 80, "rt")
q.box("midimap", "<b>MIDI mapper</b><br>CC → paraméter · PC → preset · MIDI clock<br>+ footswitch / expression (M33)", 600, 560, 260, 80, "midi")
q.box("loader", "<b>Modell / IR betöltő</b> (core 0 szál)<br>NAM / AIDA-X / IR betöltés + bemelegítés<br>"
                "pointer-csere periódushatáron + crossfade", 910, 560, 320, 80, "linux")
q.e("q19", "mix", "ana", "", "dig", "exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
q.e("q20", "ana", "core0", "", "dig")
q.box("cap", "<b>Amp capture mód</b><br>NAM tréning-jel (eMMC) → re-amp OUT<br>visszatérő jel → recorder (SD)<br>mintapontos, latencia-mérő blippel", 1250, 545, 280, 95, "nam")
q.e("q29", "cap", "mix", "re-amp busz", "sig", "exitX=0.5;exitY=0;entryX=0.15;entryY=1;", [(1390, 505), (1605, 505)])
q.e("q26", "mix", "rec", "rec busz", "sig", "exitX=0.85;exitY=1;entryX=0.3;entryY=0;", [(1815, 500), (1978, 500)])
q.e("q27", "rec", "sdw", "", "dig")
q.e("q28", "midimap", "sdw", "MMC / gomb: rec start-stop", "midi", "exitX=0.5;exitY=1;entryX=0.5;entryY=1;", [(730, 790), (2030, 790)])
q.e("q21", "midimap", "par", "", "midi", "exitX=0;exitY=0.5;entryX=1;entryY=0.5;")
q.e("q22", "par", "g_dsp1", "", "ctl", "exitX=0.5;exitY=0;entryX=0.5;entryY=1;")
q.e("q23", "loader", "g_nam", "modell pointer", "ctl", "exitX=0.3;exitY=0;entryX=0.5;entryY=1;")
q.e("q24", "loader", "g_dsp2", "IR pointer", "ctl", "exitX=0.7;exitY=0;entryX=0.5;entryY=1;")
q.e("q25", "core0", "midimap", "ALSA seq (DIN + USB MIDI)", "midi", "exitX=0;exitY=0.5;entryX=0.5;entryY=1;")

# rules / timing notes
q.note("recn", "<b>Felvétel SD-re</b><br>• Mintapontosan együtt fut minden csatorna, mert ugyanabból a periódusból jön; a forrás preset szerint bármely pont (DI, NAM után, effekt után, mix).<br>• Az RT magon csak a tap van (egy másolat a rec ringbe, mert a munkapuffer a következő periódusban felülíródik); fájl I/O csak core 0-n.<br>• A 256 MB-os ring kb. 1 percnyi SD-akadást is elnyel 16 csatornán (96 kHz / 24 bit ≈ 4,6 MB/s); túlcsordulásnál jelzés, nem kattanás.<br>• RF64/BWF (4 GB felett is), BWF időbélyeg PTP / RTC alapján; a fejlécet periodikusan frissíti, áramszünet után helyreállítható.<br>• Vezérlés: front panel gomb (M33), MIDI MMC, web UI; kijelzőn idő, maradék hely, túlcsordulás-számláló.", 20, 990, 1560, 120)
q.note("rules", "<b>RT szabályok (core 1)</b><br>"
                "• Egy RT szál, SCHED_FIFO, izolált mag, mlockall; poll az ALSA period wake-re (vagy timer + hw_ptr)<br>"
                "• A ciklusban nincs malloc, mutex, syscall, printf vagy fájl I/O; kommunikáció csak lock-free ringen<br>"
                "• Pufferek: előre foglalva, 64 B igazítás, in-place; csak a konvolúció és a delay tart saját előzményt<br>"
                "• FPU: flush-to-zero (FZ) a denormálok ellen; Eigen/NEON, -O3 -mcpu=cortex-a55<br>"
                "• Preset-váltás: az új gráf/modell core 0-n készül, a periódushatáron pointer-csere, crossfade<br>"
                "• Watchdog: periódusonként heartbeat számláló az osztott memóriában; kimaradásnál az M33 némít, a systemd újraindítja az engine-t",
       20, 820, 900, 150)
q.note("timing", "<b>Időzítés</b><br>"
                 "• 48 kHz, periódus 32 vagy 64 minta (0,67 / 1,33 ms), 2 periódus a ringben<br>"
                 "• Becsült round-trip: kb. 2,5–4 ms (konverterekkel együtt) – mérendő<br>"
                 "• 96 kHz-es működésnél a NAM sáv 48 kHz-en fut (2× polifázisú le- és felmintavételezés)<br>"
                 "• Terhelési keret: NAM ≤ 60% a core 1-en, a többi DSP + tartalék",
       960, 820, 620, 150)
q.note("cmp", "<b>A MOD-hoz képest</b><br>A MOD eszközök NAM-ot és AIDA-X-et futtatnak LV2 pluginként, pedalboard gráfban. "
              "Itt egyetlen monolitikus engine van, ezért nincs gráfon belüli másolás. Az effekt slot API később "
              "LV2-kompatibilissé tehető, a NAM és az AIDA-X modellek formátuma ugyanaz marad.",
       1620, 820, 560, 150)

with open(OUT, "w", encoding="utf-8") as f:
    f.write('<mxfile host="drawio" version="24.0.0">\n')
    f.write(p.xml() + "\n" + q.xml() + "\n")
    f.write("</mxfile>\n")
print("wrote", OUT)
