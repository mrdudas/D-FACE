# D-FACE i.MX93 – MYC-LMX9X láb-hozzárendelés (tervezet)

Forrás: `MYC-LMX9X-PinList-V1.1-250730.xlsx`, `MYC-LMX9X Product Manual-V1.3.pdf`,
BSP `MYD-LMX9X-Linux-L6.12.49-V2.0.0`. A modul CPU-ja MIMX9352CVVXMAB (2× A55 1,7 GHz, M33 250 MHz).

## Audio

| Funkció | Periféria | Modul láb (jel) | I/O szint | Megjegyzés |
|---|---|---|---|---|
| DAC TDM8 kimenet | SAI1 TX_DATA[0] | A35 SAI1_TXD0 | 3,3 V | PCM3168A DIN1 |
| ADC TDM4 bemenet | SAI1 RX_DATA[0] | A36 SAI1_RXD0 | 3,3 V | TLV320ADC5140 SDOUT |
| BCLK (TX+RX közös) | SAI1 TX_BCLK | A34 SAI1_TXC | 3,3 V | RX szinkron módban a TX órajeleit használja |
| FS (TX+RX közös) | SAI1 TX_SYNC | A33 SAI1_TXFS | 3,3 V | |
| MCLK be (Si5351) | SAI1 MCLK | A31 UART2_RXD (alt) | 3,3 V | Ezzel az M33 debug UART-nak csak a TX-e marad meg |
| AES3 TDM8 → RP2354 | SAI3 TX_DATA[0] | C25 GPIO2_IO21 | 3,3 V | |
| SAI3 BCLK | SAI3 TX_BCLK | C19 GPIO2_IO16 | 3,3 V | |
| SAI3 FS | SAI3 TX_SYNC | C30 GPIO2_IO26 (alt) | 3,3 V | |
| SAI3 MCLK be (Si5351) | SAI3 MCLK | C20 GPIO2_IO17 | 3,3 V | |
| Tartalék: SAI2, 4 TX + 4 RX lane | SAI2 | ENET2_* lábak (B5–B19) | 1,8 V | Csak akkor, ha az ENET2 nem kell; szintillesztés kell |

Az SAI1-nek a modulon 1 TX és 1 RX lane-je van, és ez pont elég: TDM8 ki a DAC-ra, TDM4 be az ADC-ről.

## Tárolás, hálózat, USB

| Funkció | Periféria | Láb | Szint | Megjegyzés |
|---|---|---|---|---|
| SD kártya (felvétel) | uSDHC2 | A19–A25 (SD2_*) | 1,8/3,3 V (NVCCIO_SD2) | A VDD_SD2 a modulon NC: a kártya tápkapcsolója a hordozópanelen van |
| Wi-Fi modul (SDIO) | uSDHC3 | C43–C48 (SD3_*) | 1,8 V | Dedikált lábak, nincs ütközés |
| Bluetooth HCI UART | LPUART5 TX/RX/CTS/RTS | C1–C4 (GPIO2_IO00–03) | 3,3 V | Hardveres flow controllal |
| AES67 / PTP | ENET_QOS (TSN) RGMII | B1–B3, B21–B32 | 1,8 V | PHY a hordozópanelen (az EVK-n YT8531) |
| USB device (UAC2 + ACM + MIDI) | USB1 | D16/D17, A44, A46 | 3,3 V | |
| USB host (MIDI kontrollerek) | USB2 | D19/D20, A43, A45 | 3,3 V | Szabad port: USB-MIDI host vagy USB Wi-Fi |

## Front panel, vezérlés (M33)

| Funkció | Periféria | Láb | Szint | Megjegyzés |
|---|---|---|---|---|
| ST7789 kijelző | LPSPI7 PCS0/SOUT/SCK | C5, C7, C8 (GPIO2_IO04/06/07) | 3,3 V | DC: C6 GPIO2_IO05 GPIO-ként; RES: IO-bővítő |
| WS2812 lánc 1–3 | FlexIO1 [10], [11], [13] | C13, C14, C16 | 3,3 V | 5 V-os szintillesztő kell |
| Enkóder A/B + gomb | GPIO | C15, C17, C18 (GPIO2_IO12/14/15) | 3,3 V | |
| NJW1195A 3-wire (2 chip) | GPIO | C35–C37 (PDM_*, GPIO1_IO08–10) | 3,3 V | |
| Expression pedál, jack-felismerés | ADC_IN0–3 | A1–A4 | 0–1,8 V | Osztó és védelem kell |
| Bekapcsoló gomb | BBNSM ONOFF | A15 | 1,8 V | Hardveres be/ki, ébresztés |
| Táp I2C (töltő, gauge, RTC, IO-bővítő) | LPI2C3 | C32/C33 (GPIO2_IO28/29) | 3,3 V | |
| Relék (4× PAD, 4× 48 V, XLR mód, némítás), LED-ek, footswitch | I2C IO-bővítő (pl. 2× PCA9555) | LPI2C3-on | 3,3 V | Közvetlen GPIO-ra nincs elég láb |

## Linux oldal, egyéb

| Funkció | Periféria | Láb | Szint | Megjegyzés |
|---|---|---|---|---|
| Codec I2C (ADC, DAC, Si5351) | LPI2C2 | C40/C41 | 3,3 V | Az SAI1 RX_BCLK/SYNC alt funkcióit nem használjuk |
| DIN MIDI | LPUART7 TX/RX | C9, C12 (GPIO2_IO08/09) | 3,3 V | 31 250 Bd |
| RP2354 SWD + RESET | GPIO | C28, C29, C31 (GPIO2_IO24/25/27) | 3,3 V | Lásd a GPIO-bank kérdést lent |
| Tartalék | GPIO / I2C5 | C26/C27 (GPIO2_IO22/23) | 3,3 V | |
| A55 debug konzol | LPUART1 | A28/A29 | 3,3 V | |

## Nyitott kérdések

- **GPIO-bank megosztás.** A GPIO2 bankon az M33 és a Linux is használna lábakat. Ezt vagy a bank szétosztásával kell megoldani (RDC / pin-szintű tulajdonjog), vagy úgy, hogy a Linux lábai, pl. az RP2354 SWD, másik bankra kerülnek (pl. ENET2 lábak, 1,8 V, szintillesztővel).
- **MCLK bemenet.** Ellenőrizni kell az i.MX93 RM-ben, hogy az SAI1/SAI3 MCLK irányítható-e bemenetnek, és hogy a BCLK előállítható-e belőle.
- **RTC.** A modulnak nincs külön BBSM VBAT lába, ezért ha a VSYS lekapcsol, a belső RTC leáll. Ezért marad a külső RTC.

## BSP kernel (Linux 6.12.49, `myd-lmx9x-11x11_defconfig`)

| Opció | Állapot | Teendő |
|---|---|---|
| `USB_CONFIGFS_F_UAC2`, `F_MIDI`, `ACM` | be | – |
| `MMC_SDHCI_ESDHC_IMX`, `IMX_REMOTEPROC` | be | – |
| `RPMSG_CHAR` | modul | – |
| `SND_SOC_TLV320ADCX140` | a forrásban megvan (adc5140 compatible), de nincs bekapcsolva | bekapcsolni |
| `SND_SERIAL_GENERIC` (DIN MIDI) | a forrásban megvan, de nincs bekapcsolva | bekapcsolni |
| `PREEMPT_RT` | most `PREEMPT=y`; az RT opció megvan a Kconfigban | RT-re váltani, mellé `CPU_ISOLATION`, `NO_HZ_FULL` |
| `RTC_DRV_PCF85063` | nincs bekapcsolva | bekapcsolni |

## Fogyasztás (MYIR mérés, a modul önmagában)

Üresjáratban 0,69 W, teljes perifériaterheléssel 1,24 W. NAM terhelés alatt ennél több lesz, ezt mérni kell.
