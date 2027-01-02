# OnePlus Anti-Rollback (ARB) Checker

<!-- Badges -->
![GitHub Workflow Status (with event)](https://img.shields.io/github/actions/workflow/status/Bartixxx32/OnePlus-antirollchecker/check_arb.yml?style=flat-square&logo=github&label=ARB%20Checking)
![GitHub stars](https://img.shields.io/github/stars/Bartixxx32/OnePlus-antirollchecker?style=flat-square&color=yellow)
![GitHub forks](https://img.shields.io/github/forks/Bartixxx32/OnePlus-antirollchecker?style=flat-square)
![GitHub last commit](https://img.shields.io/github/last-commit/Bartixxx32/OnePlus-antirollchecker?style=flat-square)
![Python Version](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Views](https://visitor-badge.laobi.icu/badge?page_id=Bartixxx32.OnePlus-antirollchecker)
---

### 🎉 Thank You for 260 Stars! 🎉
A huge thank you to everyone who starred this repository! Your support, feedback, and contributions keep this project alive and growing. Stay awesome! 🚀

---

Automated ARB (Anti-Rollback) index tracker for OnePlus devices. This repository monitors firmware updates and tracks ARB changes over time.

> **Undetectable ARB** is a manual flag set from confirmed downgrade-brick reports (hardcoded protection), shown with a `?` ARB value. When the script cannot parse an ARB record automatically, the package is shown as **Unknown** with a `?` value.

**🌐 ARB Info Website:** [https://oparb.pages.dev/](https://oparb.pages.dev/)

## 🤖 OnePlus ARB Checker Bot

Our Telegram bot allows you to check the Anti-Rollback (ARB) index of any OnePlus firmware instantly.

- **Bot Username:** [@oparbcheckerbot](https://t.me/oparbcheckerbot)
- **Group:** [@oneplusarbchecker](https://t.me/oneplusarbchecker)
- **Supported Commands:**
  - `/check <url>` - Analyze a firmware file (Direct Download Link required)
  - `/download <device> [region]` - Fetch latest firmware & auto-check ARB
  - `/devicestatus <device>` - Show current firmware & ARB info
  - `/latest` - Show the 5 most recently discovered firmwares
  - `/help` - Show usage instructions
  - `/about` - Bot version and stats

> **Note:** The bot **only** works within the [@oneplusarbchecker](https://t.me/oneplusarbchecker) group. DM checks are disabled. Checks are powered by GitHub Actions and may take a minute to process.

### 🍻 Support the Project
If you find this tool helpful, consider buying me a beer! Your support keeps the updates coming.

[![Buy Me A Coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20beer&emoji=%F0%9F%8D%BA&slug=bartixxx32&button_colour=FFDD00&font_colour=000000&font_family=Comic&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/bartixxx32)

## 📊 Current Status

### OnePlus 16

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PYB110 | PYB110_17.0.2.302(CN01)<br><details><summary>MD5</summary><code>1b344c1a13d36be8841e1303909b2c57</code></details><br><details><summary>OTA Seed</summary><code>PYB110_11.A.49_0490_202612141916</code></details> | **1** | Major: 4, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PYB110_17.0.2.301(CN01)<br><details><summary>MD5</summary><code>3144191e9be47421397335bc010ddcfb</code></details><br><details><summary>OTA Seed</summary><code>PYB110_11.A.48_0480_202611262122</code></details> | 0 | Major: 4, Minor: 0 | 2026-12-02 | ✅ Safe |
| PYB110_17.0.1.201(CN01)<br><details><summary>MD5</summary><code>6aaf2ba845841892d2e447171630918b</code></details><br><details><summary>OTA Seed</summary><code>PYB110_11.A.44_0440_202610302310</code></details> | 0 | Major: 4, Minor: 0 | 2026-11-07 | ✅ Safe |
| PYB110_17.0.0.157(CN01)<br><details><summary>MD5</summary><code>c4feadc0eb3829c677513289fead516f</code></details><br><details><summary>OTA Seed</summary><code>PYB110_11.A.41_0410_202610202144</code></details> | 0 | Major: 4, Minor: 0 | 2026-11-08 | ✅ Safe |
| PYB110_17.0.0.155(CN01)<br><details><summary>MD5</summary><code>c318ff201a433664be964545587de3a1</code></details><br><details><summary>OTA Seed</summary><code>PYB110_11.A.14_0140_202610151306</code></details> | 0 | Major: 4, Minor: 0 | 2026-11-08 | ✅ Safe |
| PYB110_17.0.0.152(CN01)<br><details><summary>MD5</summary><code>3f14a193c0da4c188d2207354239f391</code></details><br><details><summary>OTA Seed</summary><code>PYB110_11.A.13_0130_202610101418</code></details> | 0 | Major: 4, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>


---

### OnePlus 15

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2747 | CPH2747_17.0.2.301(EX01)<br><details><summary>MD5</summary><code>8f49e93c6b43b629fab77b2ff8ba6852</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.C.86_1860_202611250543</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | CPH2747 | CPH2747_17.0.2.301(EX01)<br><details><summary>MD5</summary><code>ffb9ad1c98ba20dbdcd5ffc89470cf60</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.C.86_1860_202611250543</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2745 | CPH2745_17.0.2.301(EX01)<br><details><summary>MD5</summary><code>72e9776e63233d3cd4c5f047da0f52e0</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.C.86_1860_202611250542</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | CPH2749 | CPH2749_17.0.1.203(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3f7f9126e9cde0fc9fa608e18ecc58f0</code></details><br><details><summary>OTA Seed</summary><code>CPH2749_11.C.82_1820_202611171021</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| China | PLK110 | PLK110_17.0.2.301(CN01)<br><details><summary>MD5</summary><code>83b191b86d4e395ebbba8e01fa0a8d86</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.C.86_1860_202611250553</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2747_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>02763003c271de5d526ad43af9bfe868</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.C.80_1800_202610290518</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-16 | ✅ Safe |
| CPH2747_17.0.0.102(EX01)<br><details><summary>MD5</summary><code>76b917d90281cc4adb7ce1237140cd3e</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.75_1750_202610181121</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-28 | ✅ Safe |
| CPH2747_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>f18405ee46ef1867265e17928cc88c2d</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.48_0480_202609111034</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2747_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>01cbbeb18a0b9e22c6bda698ce2f080a</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.46_0460_202607312129</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2747_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>ff32749b3f7c7ce37e277ea881d6ba2e</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.43_0430_202607012229</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2747_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>d296b389cccf2c3cde2d5394a73ff360</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.42_0420_202606022357</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2747_16.0.7.201(EX01)<br><details><summary>MD5</summary><code>b0005a5d968deeb32e0f21adef9e239e</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.40_0400_202605071113</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-15 | ✅ Safe |
| CPH2747_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>e4c0a74a1fcab67539cf39294c60ba1c</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.33_0330_202604102049</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-18 | ✅ Safe |
| CPH2747_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>6086e417cba87486cceab28f08635b19</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.30_0300_202602270114</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-24 | ✅ Safe |
| CPH2747_16.0.3.503(EX01)<br><details><summary>MD5</summary><code>1f617649e2d5d76a5863776bb65100c0</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.27_0270_202601280009</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-16 | ✅ Safe |
| CPH2747_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>4c9d70c8dbe2b867a7e497aa063acb71</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.26_0260_202512260234</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2747_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>a5ddbd8ae6c4a86e4eac062520ac5d0a</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.25_0250_202512052343</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-11 | ✅ Safe |
| CPH2747_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>e6da9981cab374beeae4ddbba4e8d083</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.22_0220_202511110028</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2747_17.0.1.203(EX01)<br><details><summary>MD5</summary><code>a961d71af8960865d29b2c8e1000c98e</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.C.82_1820_202611171020</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-25 | ✅ Safe |
| CPH2747_17.0.0.102(EX01)<br><details><summary>MD5</summary><code>a6bf88cff01e3287561234232f4f2136</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.75_1750_202610181121</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2747_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>0bbca58fb5e96afba8afcedf7dc8e771</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.48_0480_202609111034</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2747_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>efe722a4f9b1b185ea4996aa32494704</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.46_0460_202607312129</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2747_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>2b88ed55f20d84630ab8abd852e2a801</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.43_0430_202607012229</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-23 | ✅ Safe |
| CPH2747_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>a868c92180f0ca8cb2aa855d97c937df</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.42_0420_202606022357</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-20 | ✅ Safe |
| CPH2747_16.0.7.201(EX01)<br><details><summary>MD5</summary><code>fc7c76ca2428f20a7601492ae1f08258</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.40_0400_202605071113</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-15 | ✅ Safe |
| CPH2747_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>45f0790c8808f31d27bbaed5e28f5781</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.33_0330_202604102049</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-19 | ✅ Safe |
| CPH2747_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>529891ce7bbbaf52357a7fdee83431ff</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.30_0300_202602270114</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-24 | ✅ Safe |
| CPH2747_16.0.3.503(EX01)<br><details><summary>MD5</summary><code>aead3e10aadb3ff506ae0673a110f8c6</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.27_0270_202601280009</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2747_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>fbaeb7dc54da345cf94aeeced0af502c</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.26_0260_202512260234</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-08 | ✅ Safe |
| CPH2747_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>9e39c1366c03ff0f8f50a8d49a252ad7</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.25_0250_202512052343</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2747_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>2ff1781d46561bf44a0eb40c128390a4</code></details><br><details><summary>OTA Seed</summary><code>CPH2747_11.A.22_0220_202511110028</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2745_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>51e2aa56649482ce9c6941430c333dbd</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.C.80_1800_202610290517</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2745_17.0.0.102(EX01)<br><details><summary>MD5</summary><code>fedc90595e398e735acf66b9c37a7f56</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.75_1750_202610181120</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2745_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>5114c2acf395b280c32265b95d8db95e</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.48_0480_202609111033</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-20 | ✅ Safe |
| CPH2745_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>27466b035e8a04bc244aafcb38c88ee2</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.46_0460_202607312128</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2745_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>d2989d5dd9fa2f666ea71d7add31456d</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.43_0430_202607012228</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2745_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>650355d564fd488164ea9f86b0114496</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.42_0420_202606022356</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-08 | ✅ Safe |
| CPH2745_16.0.7.201(EX01)<br><details><summary>MD5</summary><code>5fb43a8766343df4f0a378535673a931</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.40_0400_202605071112</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-09 | ✅ Safe |
| CPH2745_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>0318988062a72a31d0095e7cc9cff92a</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.33_0330_202604102048</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-09 | ✅ Safe |
| CPH2745_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>d4bd922b0f7b55021795751e74bbf009</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.32_0320_202603280054</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2745_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>b01f22e57655584a93a7e6051752f4c4</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.30_0300_202602270113</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-06 | ✅ Safe |
| CPH2745_16.0.3.503(EX01)<br><details><summary>MD5</summary><code>e9e6a68cc908913ac7a03578dc41366d</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.27_0270_202601280008</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2745_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>3b72808a5cd0d8133fb7311e53f5f7e3</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.26_0260_202512260233</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2745_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>45404f2227169e79b328fde3c008aef6</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.25_0250_202512052342</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2745_16.0.1.305(EX01)<br><details><summary>MD5</summary><code>2b6eca2467b6456e921574278b1d3a89</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.24_0240_202511231154</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2745_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>3e1530d09182e7a10cd673b6d142d0fc</code></details><br><details><summary>OTA Seed</summary><code>CPH2745_11.A.22_0220_202511110029</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2749_17.0.0.102(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3bbab46414e5c6e4711cce5e83e0d691</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2749_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>469cb6082222492659ef0f9bbcd31a7a</code></details><br><details><summary>OTA Seed</summary><code>CPH2749_11.A.43_0430_202607012228</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2749_16.0.7.202(EX01)<br><details><summary>MD5</summary><code>204ab1aa6812164df4d35bb4cfa96de6</code></details><br><details><summary>OTA Seed</summary><code>CPH2749_11.A.41_0410_202605192134</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2749_16.0.3.503(EX01)<br><details><summary>MD5</summary><code>f853e954f36295564dc055cf9dd6ff8e</code></details><br><details><summary>OTA Seed</summary><code>CPH2749_11.A.27_0270_202601280008</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2749_16.0.2.401(EX01) 🧩 **ARB checked from incremental** | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLK110_17.0.1.201(CN01)<br><details><summary>MD5</summary><code>24e9049cd27d03a2e5d5dd2d2d466d41</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.C.80_1800_202610290542</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-11 | ✅ Safe |
| PLK110_17.0.0.105(CN01)<br><details><summary>MD5</summary><code>23541cc2dacaa0af4020c8aff60b3d96</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.C.76_1760_202610051308</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-09 | ✅ Safe |
| PLK110_17.0.0.102(CN01)<br><details><summary>MD5</summary><code>56745dd76b1f4872583cf224d2e9d2f6</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.C.75_1750_202609240641</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLK110_16.0.10.502(CN01)<br><details><summary>MD5</summary><code>b7bb3c38d5ab12ec276fcadff4e30222</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.75_0750_202609100021</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-20 | ✅ Safe |
| PLK110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>2cbe1af4dece932fff62c81f5e6dbb68</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-09 | ✅ Safe |
| PLK110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>8fdbfd42136ac85e4a763129491a2b7f</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.68_0680_202606250030</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-02 | ✅ Safe |
| PLK110_16.0.8.302(CN01)<br><details><summary>MD5</summary><code>2d0b064afc1f4b6a14be08c145675f84</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.67_0670_202606152347</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-03 | ✅ Safe |
| PLK110_16.0.8.301(CN01)<br><details><summary>MD5</summary><code>65d2d81db01d26b927d6c85b0ea326f0</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.66_0660_202605280626</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-23 | ✅ Safe |
| PLK110_16.0.7.207(CN01)<br><details><summary>MD5</summary><code>ef665e808208196e826d450d898e4f0d</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.64_0640_202605182124</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-03 | ✅ Safe |
| PLK110_16.0.7.206(CN01)<br><details><summary>MD5</summary><code>c6b58a0acdd0b5854d3a9d7ac192ea2c</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.63_0630_202605061316</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-24 | ✅ Safe |
| PLK110_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>da74d6223be403d8b7a6d7c1e041baa1</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.47_0470_202604091338</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-08 | ✅ Safe |
| PLK110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>9e9688532ff5ec1eb19b4ca9de363199</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.46_0460_202603042220</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| PLK110_16.0.3.503(CN01)<br><details><summary>MD5</summary><code>0912b44f2bcc36beec783941e1016c47</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.42_0420_202601130103</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PLK110_16.0.3.502(CN01)<br><details><summary>MD5</summary><code>2620712413a1f04dfae81b64ec32eb6e</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.41_0410_202601040056</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| PLK110_16.0.2.402(CN01)<br><details><summary>MD5</summary><code>6e5ecbdbd9f49e6e5d054340f52b9641</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.37_0370_202512122226</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLK110_16.0.2.401(CN01)<br><details><summary>MD5</summary><code>6866e32183304023149907b7899c1963</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.35_0350_202512032352</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PLK110_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>18f1654b5f21e2af8c19190042a3c612</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.33_0330_202511131500</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| PLK110_16.0.0.211(CN01)<br><details><summary>MD5</summary><code>f2a24e0321a88315e6a229a49a651544</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.32_0320_202511062205</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLK110_16.0.0.210(CN01)<br><details><summary>MD5</summary><code>93ea2f91961c0aef9b06d66f43da5fbb</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.31_0310_202511031936</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLK110_16.0.0.208(CN01)<br><details><summary>MD5</summary><code>972de7e37c1a7703874c61fb2ba8e0b6</code></details><br><details><summary>OTA Seed</summary><code>PLK110_11.A.25_0250_202510232056</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>


---

### OnePlus 15R

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2769 | CPH2769_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>c87aa399f283f74836283c856701a739</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.C.18_1180_202612071313</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | CPH2769 | CPH2769_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>ad943210661360ee8510e2c30f2bd011</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.C.18_1180_202612071313</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| India | CPH2767 | CPH2767_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>b4e00530e5cae59832438163a1184700</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.C.18_1180_202612071312</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | CPH2771 | CPH2771_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7e582b99e7cadf24fbb5bf379bc2dbdb</code></details><br><details><summary>OTA Seed</summary><code>CPH2771_11.C.17_1170_202611052046</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2769_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>e733849115b91c35b76f25e000f336f2</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.C.17_1170_202611052047</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-26 | ✅ Safe |
| CPH2769_17.0.0.106(EX01)<br><details><summary>MD5</summary><code>5114eef7a9b2924c9e5a0e0ec32ef02c</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.16_1160_202610211249</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-31 | ✅ Safe |
| CPH2769_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>cada613891a83ed763b2ab6c873446b0</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.52_0520_202609111127</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2769_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>f9deca6bd51f457149cac92816cc5cea</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.51_0510_202608102211</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-27 | ✅ Safe |
| CPH2769_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>dec4a1753e117fb9fdff8a7cfd22eaa5</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.49_0490_202607102252</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2769_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>901ef01e7381013d7fce57dfebfa773e</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.47_0470_202606060132</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-22 | ✅ Safe |
| CPH2769_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>a4834ee837a00623e3ea91584ddbe513</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.46_0460_202605090142</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-29 | ✅ Safe |
| CPH2769_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>ffb1c3aa990044f327a8171e6162af21</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.36_0360_202603102343</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2769_16.0.3.503(EX01)<br><details><summary>MD5</summary><code>bbf8456ba035fd52691af46cf4d87222</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.34_0340_202602032331</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2769_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>cb319baa6d71168d9743f4b0492859f5</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.32_0320_202601201439</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2769_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>557df71dadd39f65968ad8bbc0ce2293</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.29_0290_202512310232</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-06 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2769_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>5ebd65fa2f75a2cf4e3c1d866ac15e49</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.C.17_1170_202611052047</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2769_17.0.0.106(EX01)<br><details><summary>MD5</summary><code>26d67036e96c9e109c02bea7dc50210f</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.16_1160_202610211249</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2769_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>4a2db16fc788b2a287e2fe069af46c53</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.52_0520_202609111127</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-09 | ✅ Safe |
| CPH2769_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>cd3119ca3a50d88cbfb21ea5f7f2dc00</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.51_0510_202608102211</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2769_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>6274539f5aacc16ad7fd85a08989eca6</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.49_0490_202607102252</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-24 | ✅ Safe |
| CPH2769_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>8a6301512fb52435b326267dbcda4b1d</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.47_0470_202606060132</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2769_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>954065b5798bb138339848fd8249a71f</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.46_0460_202605090142</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-26 | ✅ Safe |
| CPH2769_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>d2fe430aa902110c362112888bc3046e</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.38_0380_202604021323</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-20 | ✅ Safe |
| CPH2769_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>8ed18c461d884a4b5108147840644bb7</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2769_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>44828fb8b432f3c38dadef0d7cb7f400</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.32_0320_202601201439</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2769_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>77e4748592f464726b8d72f6614d2875</code></details><br><details><summary>OTA Seed</summary><code>CPH2769_11.A.29_0290_202512310232</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2767_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>e632730641900aa4f8e4239d90d0e403</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.C.17_1170_202611052046</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-16 | ✅ Safe |
| CPH2767_17.0.0.106(EX01)<br><details><summary>MD5</summary><code>0800053831509198c539ee8674d0be03</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.16_1160_202610211248</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-27 | ✅ Safe |
| CPH2767_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>acb8e9fd9c2045a1d1eba7d2e2f10d78</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.52_0520_202609111126</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-20 | ✅ Safe |
| CPH2767_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>c097d766c3b13cec60b1b076fdf2be3e</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.51_0510_202608102210</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2767_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>e1c7c856336422af11cd999263f5b5d0</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.49_0490_202607102253</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2767_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>e868d2b554b76d0c520dc513e0d1d361</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.47_0470_202606060131</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2767_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>0de34b0240e5938852c183d8849cc789</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.46_0460_202605090141</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-16 | ✅ Safe |
| CPH2767_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>13f5c6f6338480d641c381e2644dd3f7</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.36_0360_202603102342</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-15 | ✅ Safe |
| CPH2767_16.0.3.503(EX01)<br><details><summary>MD5</summary><code>2c9829fafdd4921812f293a4e3ed2d26</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.34_0340_202602032330</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2767_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>b66486ede893305d3c4b297cef45d3f2</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.32_0320_202601201438</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2767_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>310d2f5237de8789f0cb8f886b4c0bb4</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.29_0290_202512310231</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2767_16.0.1.305(EX01)<br><details><summary>MD5</summary><code>40f81334dddadd8e1917148c57cbc713</code></details><br><details><summary>OTA Seed</summary><code>CPH2767_11.A.26_0260_202512100026</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2771_16.0.10.600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7258cef4df4cdf2a03bd055be6311e94</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |

</details>


---

### OnePlus 15T

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PLZ110 | PLZ110_17.0.2.301(CN01)<br><details><summary>MD5</summary><code>27c8854e1a265a74ac94b1d735328900</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.C.25_1250_202612042338</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLZ110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>9c879889fc0cabba20982922b528c0e2</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.C.18_1180_202611040742</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PLZ110_17.0.0.107(CN01)<br><details><summary>MD5</summary><code>4d6df6f2b832e42e3e0e116dd8e58609</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.C.17_1170_202610051858</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-09 | ✅ Safe |
| PLZ110_17.0.0.106(CN01)<br><details><summary>MD5</summary><code>ae75a29627fa341be311e9cdb6603ba1</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.C.16_1160_202609240642</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-28 | ✅ Safe |
| PLZ110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>c613b61ceaf628f331eefc5856f3d88f</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.37_0370_202607300001</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PLZ110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>b5b3730e9d5f92f6ba4ef5a6685ce384</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.33_0330_202606250758</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| PLZ110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>cb6375da24d98d90048a13f9d6a67d5f</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.31_0310_202605280615</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PLZ110_16.0.7.201(CN01)<br><details><summary>MD5</summary><code>55f12e234207b43bcfcd81ae36828d6c</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.30_0300_202605140820</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLZ110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>80ad2fbae8b1b4d167e9f70316753eca</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.29_0290_202604240127</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-20 | ✅ Safe |
| PLZ110_16.0.5.703(CN01)<br><details><summary>MD5</summary><code>48f9cceb8612a45706d33d9f7ae405ac</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.19_0190_202604090054</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-09 | ✅ Safe |
| PLZ110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>b347f3dd914bb44b809bb5297aea73ac</code></details><br><details><summary>OTA Seed</summary><code>PLZ110_11.A.17_0170_202603140620</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-09 | ✅ Safe |

</details>


---

### OnePlus 13

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2653 | CPH2653_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>a3db0cf9bcd2102087d70bb35e88a35e</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.H.10_3100_202612081708</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| Europe | CPH2653 | CPH2653_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>ead491fac4bbda37ac82e615da2e522f</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.H.10_3100_202612081708</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| India | CPH2649 | CPH2649_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>47be82faccfaa93c46a403defb1886e3</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.H.10_3100_202612081707</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| North America | CPH2655 | CPH2655_17.0.1.203(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a96b4cf47bfa9e135fab09cbeaf9673a</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.H.09_3090_202611241126</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| China | PJZ110 | PJZ110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>4f38212d4878d254bc9fe1cc0fb55db4</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.F.11_2110_202612081718</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2653_17.0.1.202(EX01)<br><details><summary>MD5</summary><code>56297fb07cd2b50a42c3b79723237972</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.H.08_3080_202611130254</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| CPH2653_17.0.0.102(EX01)<br><details><summary>MD5</summary><code>04bb82938d782824efb252891dc2b806</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.05_3050_202610210134</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-03 | ❌ Protected |
| CPH2653_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>d1ad561d34a539c2c5bf3005bc2bc0ef</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.94_2940_202609141259</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-12 | ❌ Protected |
| CPH2653_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>3531ddd50c5b229d68a690de1e0a4103</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.93_2930_202608071055</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2653_16.0.9.402(EX01)<br><details><summary>MD5</summary><code>e3f642ed721b645660403fdda8b842c6</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.92_2920_202607071721</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-29 | ❌ Protected |
| CPH2653_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>c2efa338e688545a0b568ea6bb381dc7</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.91_2910_202607050051</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-28 | ❌ Protected |
| CPH2653_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>fd6b67496242dce6b2201add3ddddced</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.90_2900_202606032317</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-17 | ❌ Protected |
| CPH2653_16.0.7.201(EX01)<br><details><summary>MD5</summary><code>677bceae8e8b2ebd370d5c06e0ae2ce8</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.89_2890_202605091219</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-24 | ❌ Protected |
| CPH2653_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>bd7bffda1812ac8732704fb38a0fc1c8</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.88_2880_202604012206</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-25 | ❌ Protected |
| CPH2653_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>385877a9463d7b5de2f5a2ffea4a12d6</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.86_2860_202603061817</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| CPH2653_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>55382e1f872388d09a539d64ce09d65e</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.85_2850_202601060236</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-24 | ❌ Protected |
| CPH2653_16.0.2.402(EX01)<br><details><summary>MD5</summary><code>515f5110ca780fda710ef1ff1ad9f100</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.83_2830_202512070006</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2653_16.0.1.304(EX01)<br><details><summary>MD5</summary><code>e854bde9b2f472d1cfb499c886b1cbe9</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.80_2800_202511110338</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-06 | ✅ Safe |
| CPH2653_16.0.0.210(EX01)<br><details><summary>MD5</summary><code>2dfc7934f7610af104e094e1a8f43cb1</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.74_2740_202510230520</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2653_15.0.0.864(EX01)<br><details><summary>MD5</summary><code>fdde59c8fb76a88491b44d44b8d2797d</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.C.70_1700_202510060039</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2653_15.0.0.860(EX01)<br><details><summary>OTA Seed</summary><code>CPH2653_11.C.68_1680_202508292048</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2653_15.0.0.850(EX01)<br><details><summary>OTA Seed</summary><code>CPH2653_11.C.67_1670_202508051945</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2653_15.0.0.840(EX01)<br><details><summary>MD5</summary><code>ebe51460e13e7bbae7905cd79c07b09d</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.C.65_1650_202507071509</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2653_17.0.1.202(EX01)<br><details><summary>MD5</summary><code>d046f4e15477e949dab6d949f9f8272a</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.H.08_3080_202611130254</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2653_17.0.0.102(EX01)<br><details><summary>MD5</summary><code>a5c990650585cb4733365ae6171b8a68</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.05_3050_202610210134</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2653_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>d163fc51f9629c2f2ba6b6cc557a1f95</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.94_2940_202609141259</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2653_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>430b63773eaeab3f03df9aeafcf72873</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.93_2930_202608071055</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-16 | ❌ Protected |
| CPH2653_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>4e82c1e89828c614b644a9ea908d972a</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.91_2910_202607050051</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-22 | ❌ Protected |
| CPH2653_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>bf13e97fa069c2b690e3a9997593baef</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.90_2900_202606032317</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-27 | ❌ Protected |
| CPH2653_16.0.7.201(EX01)<br><details><summary>MD5</summary><code>bb0f615b0156ac9a9ab2df48d9530b3b</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.89_2890_202605091219</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2653_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>5eb404fefe6c48fd4996f25bda682034</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.88_2880_202604012206</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2653_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>23318bec5be6849803c95d47c0e7d8f8</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.86_2860_202603061817</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| CPH2653_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>4a5640ac2917ad8baeb334b286572b46</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.85_2850_202601060236</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-24 | ❌ Protected |
| CPH2653_16.0.2.402(EX01)<br><details><summary>MD5</summary><code>8a63e3f165b7ed13be5bb2bf6517e365</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.83_2830_202512070006</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2653_16.0.1.304(EX01)<br><details><summary>MD5</summary><code>1c8603874051bc2dd5e5d001ffaf3fe2</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.F.80_2800_202511110338</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2653_15.0.0.864(EX01)<br><details><summary>MD5</summary><code>eee24307e73dd6ec6d2abbef660e1b42</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.C.70_1700_202510060039</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2653_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>c702554a85e63c7afd930241112ea3bc</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.C.68_1680_202508292048</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2653_15.0.0.850(EX01)<br><details><summary>OTA Seed</summary><code>CPH2653_11.C.67_1670_202508051945</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2653_15.0.0.840(EX01)<br><details><summary>MD5</summary><code>30deca63e7fe269fa319313e29c7e6cf</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.C.65_1650_202507071509</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2649_17.0.1.202(EX01)<br><details><summary>MD5</summary><code>e7af302fb008dbf86589c593d5d8d7da</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.H.08_3080_202611130253</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2649_17.0.0.102(EX01)<br><details><summary>MD5</summary><code>c30c01967a0fef250a69608d7173592d</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.H.05_3050_202610210133</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-28 | ❌ Protected |
| CPH2649_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>5e117f0e20529af43b280c82a6e88458</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.94_2940_202609141258</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-12 | ❌ Protected |
| CPH2649_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>32b8fa2cd3cc2d8e5ff1b7411211529a</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.93_2930_202608071054</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2649_16.0.9.402(EX01)<br><details><summary>MD5</summary><code>5f1e9815a8171f76d276fe160b26c8b7</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.92_2920_202607071720</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-28 | ❌ Protected |
| CPH2649_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>83949d825358fae6d52acdfa2c9bdaca</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.91_2910_202607050050</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-23 | ❌ Protected |
| CPH2649_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>1a3a1364e8ed5bae71a0bab4008b0485</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.90_2900_202606032316</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-13 | ❌ Protected |
| CPH2649_16.0.7.201(EX01)<br><details><summary>MD5</summary><code>5d9c6f88d64fff22d6f6ca659e4dfc1f</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.89_2890_202605091218</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2649_16.0.5.703(EX01)<br><details><summary>MD5</summary><code>0efa2594bf5466c84bafd4e19073d95e</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.88_2880_202604012207</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-14 | ❌ Protected |
| CPH2649_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>6998133c921d754bf06e693455aabcdc</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.86_2860_202603061816</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-13 | ❌ Protected |
| CPH2649_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>c5987fd6c9052e39b5dce573883b2f97</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.85_2850_202601060235</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2649_16.0.2.402(EX01)<br><details><summary>MD5</summary><code>b8bb28a60b49b828a5e5fb93a9a76c55</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.83_2830_202512070007</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2649_16.0.1.304(EX01)<br><details><summary>MD5</summary><code>d9b18f26264785200dfcdf42e625338c</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.80_2800_202511110337</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2649_16.0.0.210(EX01)<br><details><summary>MD5</summary><code>9207f5e5aa09b192946b30026f6569d3</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.F.74_2740_202510230519</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2649_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>7792bdabc5d756298ab6891d6fa4711c</code></details><br><details><summary>OTA Seed</summary><code>CPH2653_11.C.70_1700_202510060039</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2649_15.0.0.850(EX01)<br><details><summary>MD5</summary><code>a7e3d9e38b3b66e2d72525858482796f</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.C.67_1670_202508051944</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2649_15.0.0.840(EX01)<br><details><summary>MD5</summary><code>2bbed39cc6bcf27f3cae7a651c54fee7</code></details><br><details><summary>OTA Seed</summary><code>CPH2649_11.C.65_1650_202507071508</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2655_16.0.10.600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>e76723574959581e5546f125e0dfac98</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.F.94_2940_202609141258</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |
| CPH2655_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>f509b51f6c8e34c7e18c05effc2e923e</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.F.90_2900_202606032316</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |
| CPH2655_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>73a6c7d88e6ded5176017be8b5104718</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.F.85_2850_202601060235</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |
| CPH2655_16.0.2.403(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>84c72e90073d6fd26b3d0a9e58fdaa3a</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.F.84_2840_202512200150</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_16.0.1.304(EX01) 🧩 **ARB checked from incremental** | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_16.0.0.213(EX01) 🧩 **ARB checked from incremental** | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_15.0.0.864(EX01) 🧩 **ARB checked from incremental** | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_15.0.0.862(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>5ca5b24adee8b70272042cd04d95f041</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.C.69_1690_202509191732</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_15.0.0.850(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>122d718fe6b08ea6dc656d656c074e34</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.C.67_1670_202508051944</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2655_15.0.0.832(EX01)<br><details><summary>MD5</summary><code>7d0ce94be24263393454ae140889a523</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.C.65_1651_202507071509</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| CPH2655_15.0.0.822(EX01)<br><details><summary>MD5</summary><code>7a557aa5fe2549516c99768aa8748598</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.C.55_1550_202505162025</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_15.0.0.703(EX01)<br><details><summary>MD5</summary><code>9fe4f81e9154797f64ba1a5c3b7c1495</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.A.45_0450_202503211524</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2655_15.0.0.405(EX01)<br><details><summary>MD5</summary><code>5b693110ced8964a707defcd198acfc4</code></details><br><details><summary>OTA Seed</summary><code>CPH2655_11.C.65_1650_202507071509</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PJZ110_17.0.1.202(CN01)<br><details><summary>MD5</summary><code>ec8c5cee5e0fa04d89fd6ece03069216</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.F.10_2100_202611130306</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| PJZ110_17.0.0.103(CN01)<br><details><summary>MD5</summary><code>ef71905c53243c0f2c75c2b64ac6edde</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.F.07_2070_202610080010</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-12 | ❌ Protected |
| PJZ110_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>6bd2956979795c267a062462ad7fc50f</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.93_1930_202608031342</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-14 | ❌ Protected |
| PJZ110_16.0.9.402(CN01)<br><details><summary>MD5</summary><code>3d1b183bf4edd4f785675c6e5f770a69</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.92_1920_202607071800</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-29 | ❌ Protected |
| PJZ110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>d5a4233c25e2890a70909fc5eff74d7b</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.91_1910_202607021252</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| PJZ110_16.0.8.301(CN01)<br><details><summary>MD5</summary><code>498a7b0a15616fcfec77416681bda790</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.90_1900_202606022330</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-09 | ❌ Protected |
| PJZ110_16.0.7.201(CN01)<br><details><summary>MD5</summary><code>afc5eb1ec721995687d4f27833d0f8e0</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.89_1890_202604292214</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| PJZ110_16.0.5.703(CN01)<br><details><summary>MD5</summary><code>2cc8031b2589dd4e80bd3c93326c7c7e</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.88_1880_202604101200</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-11 | ❌ Protected |
| PJZ110_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>e79027edfae91a2594e965cc21b14f99</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.87_1870_202604042014</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-13 | ❌ Protected |
| PJZ110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>552380013ed612435e17774068d3dc38</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.86_1860_202603040058</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| PJZ110_16.0.3.502(CN01)<br><details><summary>MD5</summary><code>adbce2f7f46d081e68a87bb75b524fd0</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.85_1850_202601281636</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| PJZ110_16.0.3.501(CN01)<br><details><summary>MD5</summary><code>084a427ff00012ce4b2dbeb683f1601d</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.84_1840_202601060309</code></details> | 1 | Major: 3, Minor: 0 | 2026-02-04 | ❌ Protected |
| PJZ110_16.0.2.403(CN01)<br><details><summary>MD5</summary><code>e88c0d89f3feffed5dc9e8d5c4ce99fb</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.83_1830_202512070008</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-11 | ✅ Safe |
| PJZ110_16.0.1.303(CN01)<br><details><summary>MD5</summary><code>bbe9311fd7953f89af8faa8863920654</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.80_1800_202511091616</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| PJZ110_16.0.0.212(EX01)<br><details><summary>MD5</summary><code>2cd31ab98ebfd28e0331bcabdffcb976</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.C.74_1740_202510242212</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| PJZ110_15.0.0.861(CN01)<br><details><summary>MD5</summary><code>6a1b98c8c414f766adc59dac39ab7ade</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.A.79_0790_202509190232</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PJZ110_15.0.0.860(CN01)<br><details><summary>MD5</summary><code>aeacbcf1b173abc12de66368e45087f7</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.A.78_0780_202508271632</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PJZ110_15.0.0.851(CN01)<br><details><summary>MD5</summary><code>bf5cc5ab6653741a35f3f42bdd2081ca</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.A.77_0770_202508130220</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PJZ110_15.0.0.840(CN01)<br><details><summary>MD5</summary><code>bdf84a5a2a209d4fa1f546fed820d01c</code></details><br><details><summary>OTA Seed</summary><code>PJZ110_11.A.73_0730_202506302156</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus 13R

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2645 | CPH2645_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>432c55b4412695cd14754bfad2399b98</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.H.35_3350_202612080030</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| Europe | CPH2645 | CPH2645_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>56ca5964601ae9b8e30ed02dcae7462c</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.H.35_3350_202612080030</code></details> | **1** | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| India | CPH2691 | CPH2691_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>7bb920129447df62cc86cd1086e88193</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.H.35_3350_202612080029</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| North America | CPH2647 | CPH2647_17.0.0.106(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>013a3c52a66d9fac8da69c35b759bedc</code></details><br><details><summary>OTA Seed</summary><code>CPH2647_11.H.34_3340_202611042036</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2645_17.0.0.105(EX01)<br><details><summary>MD5</summary><code>d0cf140fd31c7f28ac93e79c605646e5</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.31_3310_202610211519</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2645_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>4798301016a2e1bc344cda05afdfcedb</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.57_2570_202609141925</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2645_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>46514c530bfd2d7a3a860bff3b2a7a1d</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.56_2560_202608122321</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2645_16.0.9.402(EX01)<br><details><summary>MD5</summary><code>f75de7b93425005bd77f01c2553e4ed2</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.55_2550_202607141127</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| CPH2645_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>335cafe2bf5f48fabad742afce1ae9fe</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.53_2530_202606082349</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-28 | ❌ Protected |
| CPH2645_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>e7e9aacbd19bbc8e2318f8df505cc6c0</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-26 | ❌ Protected |
| CPH2645_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>9d947f896823878e3a32a809ec76fd71</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.34_2340_202603191959</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2645_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>9fd992eaf16b4c0b2212d8675d2f57a7</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.32_2320_202601100059</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| CPH2645_16.0.0.205(EX01)<br><details><summary>MD5</summary><code>72c1aa34316c7ee6ba23b39be0edb5ea</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.23_2230_202510311834</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2645_15.0.0.871(EX01)<br><details><summary>MD5</summary><code>dec1cc4c7c37f67bcbc0d0921a99a4b5</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.66_1660_202510060015</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2645_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>a090f7c9ef5d4bb789c729dd8376bf89</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.62_1620_202509031819</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2645_15.0.0.850(EX01)<br><details><summary>MD5</summary><code>7a4ecdcdb8ec576fc3960ee4c4af26e2</code></details><br><details><summary>OTA Seed</summary><code>CCPH2645_11.C.61_1610_202508072357</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |
| CPH2645_15.0.0.840(EX01)<br><details><summary>MD5</summary><code>6fec694ca97510f090bed58aebea39e6</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.60_1600_202507081931</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2645_17.0.0.105(EX01)<br><details><summary>MD5</summary><code>2ce5267bfbc2e407ec46fdab090111e9</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.H.31_3310_202610211519</code></details> | 1 | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| CPH2645_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>e14b0041b27009b22d236384ef0ddd81</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.57_2570_202609141925</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2645_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>6712affef7e15d5a299f9495b705ebfc</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.56_2560_202608122321</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2645_16.0.9.402(EX01)<br><details><summary>MD5</summary><code>62695bbacbf3641df51d90153dc54ca5</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.55_2550_202607141127</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2645_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>a469b61ea31dfee26862bda588f080b9</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.53_2530_202606082349</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-27 | ❌ Protected |
| CPH2645_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>d349dd131a05357bb753dd8dbb459144</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.52_2520_202605102103</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-26 | ❌ Protected |
| CPH2645_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>3ba2218f9e855815653d54839f50fa66</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.34_2340_202603191959</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-28 | ❌ Protected |
| CPH2645_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>fc83d78ebf942ee641d6a70bea3c2646</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.F.32_2320_202601100059</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-25 | ❌ Protected |
| CPH2645_16.0.0.205(EX01)<br><details><summary>MD5</summary><code>2af9f3eea8081a1d027d97cb62a4c686</code></details><br><details><summary>OTA Seed</summary><code>CCPH2645_11.F.23_2230_202510311834</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2645_15.0.0.871(EX01)<br><details><summary>MD5</summary><code>72c84c0f77618a85dd483d7eb3561530</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.66_1660_202510060015</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2645_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>901792cb15c4e43d6e5a1eeabe3ba91d</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.62_1620_202509031819</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |
| CPH2645_15.0.0.850(EX01)<br><details><summary>MD5</summary><code>c03cfe25321e8451076f4322708b5458</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.61_1610_202508072357</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2645_15.0.0.840(EX01)<br><details><summary>MD5</summary><code>c0a7c5363c15bb31d5bcca7553f7f4c9</code></details><br><details><summary>OTA Seed</summary><code>CPH2645_11.C.60_1600_202507081931</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2691_17.0.0.105(EX01)<br><details><summary>MD5</summary><code>cdf9aad40830604d9df60100a1778ef7</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.H.31_3310_202610211518</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2691_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>28319e787c2f41eed002216bea3c3ef1</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.57_2570_202609141924</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2691_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>e57fceae0123251445a3faf745bab0cc</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.56_2560_202608122320</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-09 | ❌ Protected |
| CPH2691_16.0.9.402(EX01)<br><details><summary>MD5</summary><code>8448ee0eb089a9a61c94391f021a1c3e</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.55_2550_202607141126</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2691_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>ad9e5852ee0216bd2670bfaf6c86c2dc</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.53_2530_202606082348</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-16 | ❌ Protected |
| CPH2691_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>2b16072f901557b5b6261f5a40288017</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.52_2520_202605102102</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-17 | ❌ Protected |
| CPH2691_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>6e491c496b73deea2dc834cd5f460d8b</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.34_2340_202603191958</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-19 | ❌ Protected |
| CPH2691_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>7052fdc3ef6ba695876c463e220b0666</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.32_2320_202601100058</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-23 | ❌ Protected |
| CPH2691_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>a4af2544839c988d898b2f7d22e9d2e5</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.31_2310_202512101848</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |
| CPH2691_16.0.1.302(EX01)<br><details><summary>MD5</summary><code>bea10f391a69cffabf770457a1c65953</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.30_2300_202511251316</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-11 | ✅ Safe |
| CPH2691_16.0.0.205(EX01)<br><details><summary>MD5</summary><code>40a9662c0c40130043b83a48daa44de5</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.F.23_2230_202510311833</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2691_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>9616225a40cc97ad0e27072aaa2fe72b</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.C.62_1620_202509031818</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2691_15.0.0.850(EX01)<br><details><summary>MD5</summary><code>3603fa27d91cc4331d34ebd2d5ae6b4c</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.C.61_1610_202508072356</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2691_15.0.0.840(EX01)<br><details><summary>MD5</summary><code>78fa8aba33757d486ff17a621dec9a7a</code></details><br><details><summary>OTA Seed</summary><code>CPH2691_11.C.60_1600_202507081930</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2647_16.0.10.600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>aefed95ff8c4cd09f1cf80e17ac1f9eb</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |

</details>


---

### OnePlus 13T

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PKX110 | PKX110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>fba5f43fc8d5323f6bb1d3a42d867986</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.F.19_2190_202612072358</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PKX110_17.0.1.201(CN01)<br><details><summary>MD5</summary><code>13fb8b11b71d8c68e22bdc77562782c8</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.F.18_2180_202611110041</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-19 | ❌ Protected |
| PKX110_17.0.0.104(CN01)<br><details><summary>MD5</summary><code>d1df5ad81556cb07044d02cce6db843a</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.F.16_2160_202610102102</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-12 | ❌ Protected |
| PKX110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>918612b11b727fb05d9c6190ce1cd8d1</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.58_1580_202608011802</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| PKX110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>782c1416f4fb1a3b7d52e98c483789e0</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.55_1550_202607141012</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-31 | ❌ Protected |
| PKX110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>7e9067d6127a8d33169b323d1ee4c83c</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.50_1500_202607012354</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-06 | ❌ Protected |
| PKX110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>d8b8d35fefb789920721e38a5edcea12</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.47_1470_202606022230</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| PKX110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>3f0a11f9d7b23d4646a345921919a719</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.46_1460_202604292022</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-09 | ❌ Protected |
| PKX110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>77e2399108c694805d711231570bc2dc</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.42_1420_202603061200</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-11 | ❌ Protected |
| PKX110_16.0.3.502(CN01)<br><details><summary>MD5</summary><code>cd9a0b7b1b34f2402637f07ad93c9639</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.40_1400_202601281536</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-11 | ❌ Protected |
| PKX110_16.0.3.501(CN01)<br><details><summary>MD5</summary><code>4b08985d35a0fa74c5041ac96d5efb0b</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.39_1390_202601062328</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-11 | ❌ Protected |
| PKX110_16.0.2.400(CN01)<br><details><summary>MD5</summary><code>9e24382675ed8ca6fede1da4b69043f7</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.38_1380_202512071934</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PKX110_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>77b376681c8ac0a7a4d1a65e0a6b12f5</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.36_1360_202511101042</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-11 | ✅ Safe |
| PKX110_16.0.0.213(CN01)<br><details><summary>MD5</summary><code>e6d61fc87ad841d90922b0703ea79d14</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.34_1340_202510310127</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKX110_16.0.0.212(CN01)<br><details><summary>MD5</summary><code>7586a65e4c837f84e913e9de040c3ad0</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.C.33_1330_202510250054</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKX110_15.0.2.601(CN01)<br><details><summary>MD5</summary><code>8f3c572fc97ec177bc66f0e1ac68682a</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.A.54_0540_202509191652</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKX110_15.0.2.500(CN01)<br><details><summary>MD5</summary><code>ee15759a9951f600c3de23b3145772b9</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.A.52_0520_202508221228</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKX110_15.0.2.401(CN01)<br><details><summary>MD5</summary><code>ab462b2c3e44b5b880b314f112656429</code></details><br><details><summary>OTA Seed</summary><code>PKX110_11.A.50_0500_202507291332</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus 13s

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| India | CPH2723 | CPH2723_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>752b040e4880a9c79e2116e05698fa75</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.F.19_2190_202612082310</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2723_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>b5fc01e4c7f8018edc29bbf23ac554cc</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.F.18_2180_202611141936</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2723_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>56082d471ca1545bf520171726eed65a</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.F.12_2120_202610210153</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-27 | ❌ Protected |
| CPH2723_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>fdd584b08957faea1e352005fc2459a3</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.59_1590_202609241332</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-15 | ❌ Protected |
| CPH2723_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>ebcccb0ea41bfe82c70b31f61342cc04</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.58_1580_202608070008</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-12 | ❌ Protected |
| CPH2723_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>7d7b89ad8e72342568a0dee0dc9764c1</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.55_1550_202607141013</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2723_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>cfd062e1bdae9086d9f587c9e6c2b84c</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.50_1500_202607051932</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-23 | ❌ Protected |
| CPH2723_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>d3207cb91375529ce63c57b0e8c8ac1c</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.48_1480_202606072112</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-13 | ❌ Protected |
| CPH2723_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>464bf8a0901693b5540818d5f59ce50f</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.45_1450_202605070200</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-12 | ❌ Protected |
| CPH2723_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>7352d39b42bef6e0bc79263925e4df51</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.40_1400_202603061042</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2723_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>8d3c3d88720a2097c02e7de193a9d969</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.39_1390_202601071154</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-13 | ❌ Protected |
| CPH2723_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>83966b4ce06e0839f885db0f1f32d674</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.38_1380_202512071936</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2723_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>7f19055c5ac85499a884c510e6494423</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.37_1370_202511110304</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-12 | ✅ Safe |
| CPH2723_16.0.0.211(EX01)<br><details><summary>MD5</summary><code>b8f70c2ec2e24c9bcadfcae362580780</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.C.32_1320_202510231252</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2723_15.0.2.601(EX01)<br><details><summary>MD5</summary><code>295320daf7b8f7c7299c0be010a689c4</code></details><br><details><summary>OTA Seed</summary><code>CPH2723_11.A.55_0550_202508261950</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-12 | ✅ Safe |

</details>


---

### OnePlus Open

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | CPH2551 | CPH2551_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>b885fe7c8471980db2387d60728d8e22</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.J.11_4110_202611051434</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2551 | CPH2551_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>da124246183d150b66ee3bbe45bf59bf</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.J.11_4110_202611051435</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | CPH2551 | CPH2551_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>36c75b259cca2d2aeefa5b54e88deeda</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.24_3240_202611132049</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2551_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>8685bf5e4ca07c22f6414bc99910079e</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.24_3240_202611132050</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2551_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>80718e6930fb290629f63dd3866c5d08</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.23_3230_202609102313</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2551_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>363756ee2772eabb0fefdbc211f5519c</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.22_3220_202607172117</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2551_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>8500cbd44a0d7cfca581d03d293c1caf</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.20_3200_202605102302</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-27 | ✅ Safe |
| CPH2551_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>b0b7acd843ad2eb4e736fae0aa079e88</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.19_3190_202603051128</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-29 | ✅ Safe |
| CPH2551_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>c6e40fec39894a2f17684fc5d826dbce</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-21 | ✅ Safe |
| CPH2551_16.0.2.400(EX01) | 0 | Major: 2, Minor: 0 | 2026-02-06 | ✅ Safe |
| CPH2551_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>37d145dd87e260c6833efcc2d65e6475</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.16_3160_202511192123</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2551_16.0.0.201(EX01)<br><details><summary>MD5</summary><code>142855cdadd173b2b515e24663b89ae9</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.14_3140_202511010001</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2551_15.0.0.863(EX01)<br><details><summary>MD5</summary><code>4f1b8c4f45cfb394c05e1ef5728b13a2</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.F.92_2920_202510060106</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2551_15.0.0.610(EX01)<br><details><summary>MD5</summary><code>e0bf4e8bf23adc7db70f06656e0b4b9b</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.F.75_2750_202502211147</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2551_14.0.0.850(EX01)<br><details><summary>MD5</summary><code>99aac9f56000f0da0f232fa3ccff4529</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.C.67_1670_202410211356</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2551_14.0.0.501(EX01)<br><details><summary>OTA Seed</summary><code>CPH2551_11.C.56_1560_202402262138</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2551_13.2.0.301(EX01)<br><details><summary>OTA Seed</summary><code>CPH2551_11.A.50_0500_202401091557</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2551_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>1cb275faf8b87bc4ef8448ad7cc99435</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.23_3230_202609102312</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2551_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>be0d692d2a721243f48599214da8f4b1</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.22_3220_202607172118</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2551_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>7fe7cbb28df8c928de225a08eb0bec34</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.20_3200_202605102303</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-22 | ✅ Safe |
| CPH2551_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>992c3916a53a72e8e0b7449a60e5c83f</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.19_3190_202603051130</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| CPH2551_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>33f9bce9ecb17b30e8f84f97c91edb7f</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-16 | ✅ Safe |
| CPH2551_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>dc72dd05d476d8ecb198014177572cbf</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.17_3170_202512152144</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2551_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>d131d0fcd87a0aa53cf5cf2549d239a2</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.16_3160_202511192122</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-21 | ✅ Safe |
| CPH2551_16.0.0.201(EX01)<br><details><summary>MD5</summary><code>0969618dfdfaaf6ca8867ac16f3dc32e</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.H.14_3140_202511010000</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2551_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>7b3a8722f2e7395367ec6d3e8851c0ba</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2551_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f2c448beb5c71d4c0f7397bc56cae288</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2551_15.0.0.822(EX01)<br><details><summary>MD5</summary><code>9ee66cf78b25acaee3681d138f04c04f</code></details><br><details><summary>OTA Seed</summary><code>CPH2551_11.F.81_2810_202505271242</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 12

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2581 | CPH2581_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>1e88978c2edd904925252f1291091fe6</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.H.15_3150_202612130023</code></details> | **1** | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| Europe | CPH2581 | CPH2581_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>4376be9dd4f95595b47dcce26a432ce2</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.H.11_3110_202610302141</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| India | CPH2573 | CPH2573_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>81a9de55fc9bc7ff1a3b3fe17fd1cc8f</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.H.15_3150_202612130025</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| North America | CPH2583 | CPH2583_17.0.0.101(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f04aa7fa4c0105716f923b266692924a</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.H.14_3140_202611271038</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| China | PJD110 | PJD110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>8664c3551edf633ec0560ff72fbb26e4</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.H.15_3150_202612130024</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2581_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>c522d4c4bd3c1c53fc4ee4306a3d150f</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.H.11_3110_202610302141</code></details> | 1 | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| CPH2581_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>cb100dbc743a6dae1d69036352db7421</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.58_2580_202610081611</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-27 | ❌ Protected |
| CPH2581_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>d35c3f5a81cc8b763f83269c556a21de</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.57_2570_202608111407</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-02 | ❌ Protected |
| CPH2581_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>cc9ec023252734bf485e7c56c016884a</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.56_2560_202607110204</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-29 | ❌ Protected |
| CPH2581_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>e8cb484c5244a14546ebee3470cf6ec6</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.54_2540_202606112019</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2581_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>abb18c3a33d3a1e9695e09c11cf8b2ba</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.50_2500_202605162118</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-29 | ❌ Protected |
| CPH2581_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>7d46f0c9123feec1c4d06e9e61133c52</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.43_2430_202603192143</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-26 | ❌ Protected |
| CPH2581_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>3386a9f7548f18e9cda8558ca851a059</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.39_2390_202601121819</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2581_16.0.0.201(EX01)<br><details><summary>MD5</summary><code>15ba498ef524eea6e173a53e390054ec</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.33_2330_202510311807</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-26 | ✅ Safe |
| CPH2581_15.0.0.863(EX01)<br><details><summary>MD5</summary><code>e4e38d8a69fec1e73ee3b897027597f0</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.C.24_2240_202510060045</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2581_15.0.0.204(EX01)<br><details><summary>MD5</summary><code>f9034c616e472c4e4e097da203fede90</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.C.53_1530_202410190426</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2581_14.0.0.850(EX01)<br><details><summary>MD5</summary><code>4922bd352fbc39f51d01af5284662327</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.A.78_0780_202409181844</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2581_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>54198f0ee0efc9b43851533bd8774349</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.58_2580_202610081611</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-28 | ❌ Protected |
| CPH2581_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>dd7a03a1ee9b1d3ca68f8b3afe068c13</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.57_2570_202608111407</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-09 | ❌ Protected |
| CPH2581_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>9b2d3db3fe4e7d9fc37706f03c4129fc</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.56_2560_202607110204</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-25 | ❌ Protected |
| CPH2581_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>19b88489bc1ef6b49dc2dc7916639fc3</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.54_2540_202606112019</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| CPH2581_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>1acebe6ba4c893fd8007c0ba8ebfa75d</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.50_2500_202605162118</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2581_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>a67c5530baf67def45927cd7bd67104f</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.43_2430_202603192143</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-27 | ❌ Protected |
| CPH2581_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>3770e5ac2f6e8750d8172ca2788bd36b</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.39_2390_202601121819</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| CPH2581_16.0.0.201(EX01)<br><details><summary>MD5</summary><code>a83aafae40f24e43e41b2c7c1be2f6ec</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.F.33_2330_202510311807</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2581_15.0.0.863(EX01)<br><details><summary>MD5</summary><code>ab9462ac5766c96daff20b425ef1df78</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.C.24_2240_202510060045</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-04 | ✅ Safe |
| CPH2581_15.0.0.204(EX01)<br><details><summary>MD5</summary><code>d9da31c8e681b27598b220b196901ab5</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.C.53_1530_202410190426</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2581_14.0.0.850(EX01)<br><details><summary>MD5</summary><code>51f474db6c5d3e1e426dd293248f2402</code></details><br><details><summary>OTA Seed</summary><code>CPH2581_11.A.78_0780_202409181844</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2573_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>ebd7b67af83b58bb785870896c1b2036</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.H.11_3110_202610302140</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2573_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>fbcae7dce301894b58311b1382ee70d4</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.58_2580_202610081610</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2573_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>70f517062350e61dbc1d4a843f568056</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.57_2570_202608111406</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-09 | ❌ Protected |
| CPH2573_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>17af17165e4d01ab2293d56725775ac2</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.56_2560_202607110203</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-24 | ❌ Protected |
| CPH2573_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>7df0890276149e99d1d2e61cc1ad3597</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.54_2540_202606112018</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| CPH2573_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>de5af4531006b658079d1ed442786a35</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.50_2500_202605162117</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-23 | ❌ Protected |
| CPH2573_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>a599a8f3fdbd426588b8f544c5b19fa3</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-22 | ❌ Protected |
| CPH2573_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>54fd9ec64be6d91bb7b68b9c14864033</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.39_2390_202601121818</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| CPH2573_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>669ed996a75edf5f511988953ffc002a</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.38_2380_202512171248</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| CPH2573_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>b66c873aa39cee31906a1257c46b5261</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.36_2360_202511201905</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2573_16.0.0.201(EX01)<br><details><summary>MD5</summary><code>84a95ef4f01c7f1c8e96a607e931af6e</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.F.33_2330_202510311806</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2573_15.0.0.860(EX01)<br><details><summary>MD5</summary><code>313e1e889a69333f6eac245871fee652</code></details><br><details><summary>OTA Seed</summary><code>CPH2573_11.C.21_2210_202509081615</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2573_15.0.0.501(EX01)<br><details><summary>OTA Seed</summary><code>CPH2573_11.C.64_1640_202501030352</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2573_14.0.0.850(EX01)<br><details><summary>OTA Seed</summary><code>CPH2573_11.A.78_0780_202409181845</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2583_16.0.10.601(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>8c422427ca613c06ea1a5675893a6fa7</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |
| CPH2583_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>5e8eaf72921f202b36f58e48e5613631</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.F.57_2570_202608111406</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |
| CPH2583_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>844b584e270d88cfe99ab058037b2f24</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.F.56_2560_202607110203</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |
| CPH2583_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>c4bf38e7b691b79f32605967303b77e0</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.F.39_2390_202601121818</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-30 | ❌ Protected |
| CPH2583_16.0.0.202(EX01) 🧩 **ARB checked from incremental** | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.863(EX01) 🧩 **ARB checked from incremental** | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.861(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b199f0be89d68e76a211e5c72ce4c406</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.22_2220_202509191612</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.850(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>28d41276d7c63ac7d416b584eec88c8a</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.98_1980_202508121853</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.832(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>40f3abba9cdfebd3da84bd574fb19f47</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.79_1790_202506261715</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.801(EX01)<br><details><summary>MD5</summary><code>36e67c136075345a06d286ba6a678018</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.70_1700_202504142234</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.702(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f9bc288a7c04b9257687d22d649155d2</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.69_1690_202503202035</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2583_15.0.0.510(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>ce24628a4131aead8c22251b48d0ef33</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.67_1670_202502141522</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.503(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f2f6a3caab54f1bf2ce75801c5bfb9df</code></details><br><details><summary>OTA Seed</summary><code>CPH2583_11.C.65_1650_202501102318</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2583_15.0.0.305(EX01) | 0 | Major: 3, Minor: 0 | 2026-11-09 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PJD110_17.0.0.100(CN01)<br><details><summary>MD5</summary><code>417effe78739e5fa2911981ebc793178</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.11_3110_202610291230</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| PJD110_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>ec2001b7d8e6b945308f152aa773a26b</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.57_2570_202608111410</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-25 | ❌ Protected |
| PJD110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>622d110ed6f4cf0da0e3fa851dd23e10</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.56_2560_202607110223</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| PJD110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>0297c653bff9a7c5089f96b01d7dab9b</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.54_2540_202606112024</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| PJD110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>0c4bc856af72aa6f8c07523945b5d827</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.50_2500_202605162130</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-26 | ❌ Protected |
| PJD110_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>f367c5627baa0880b3101814c5315da8</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.43_2430_202603192242</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-25 | ❌ Protected |
| PJD110_16.0.3.500(CN01)<br><details><summary>MD5</summary><code>50eb6ea86f6d7b2b9936b477920151aa</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.39_2390_202601141238</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-22 | ❌ Protected |
| PJD110_16.0.1.300(CN01)<br><details><summary>MD5</summary><code>2f93175745bf530adfaf3f80e0b4945a</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.36_2360_202511180124</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PJD110_16.0.0.201(CN01)<br><details><summary>MD5</summary><code>c79e0d5283b76ee44074f41ed2578378</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.F.33_2330_202510311832</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| PJD110_15.0.0.860(CN01)<br><details><summary>MD5</summary><code>bb3c50f36650178e9da4d35c1ae46f1b</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.C.82_1820_202509031656</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| PJD110_15.0.0.502(CN01)<br><details><summary>MD5</summary><code>f499e6f7683a1c87ccb1f5a83e9be433</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.C.64_1640_202501062130</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| PJD110_14.0.0.860(CN01)<br><details><summary>MD5</summary><code>9406262a0c09947dabb8f60b67ef462c</code></details><br><details><summary>OTA Seed</summary><code>PJD110_11.A.79_0790_202410090945</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus 12R

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2609 | CPH2609_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>759996a58f044bc0f6f687a3033121ea</code></details><br><details><summary>OTA Seed</summary><code>CPH2609_11.F.34_2340_202611060039</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | CPH2609 | CPH2609_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a9783e958404ef4b56a12ccc8e658002</code></details><br><details><summary>OTA Seed</summary><code>CPH2609_11.F.34_2340_202611060039</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2585 | CPH2585_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a08d9f236bc25a420e9b26290390a098</code></details><br><details><summary>OTA Seed</summary><code>CPH2585_11.H.21_3210_202611231134</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | CPH2611 | CPH2611_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>12851da78eadc2a9efb874af80b8abb3</code></details><br><details><summary>OTA Seed</summary><code>CPH2611_11.F.34_2340_202611060038</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2609_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>c5b0894201de900fb8f72741a7c6ccd5</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-22 | ✅ Safe |
| CPH2609_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>b9c03939ee9dc63d0c8ca1306a11897d</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-29 | ✅ Safe |
| CPH2609_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>970ad6b730d407802c015afbb1ab5b16</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2609_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>21b571911450b6b291bf4be623a0973b</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| CPH2609_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>3d8966b0addcc72059f43c75c910eeac</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-24 | ✅ Safe |
| CPH2609_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>27066da992805a67c321ab81caf83ff7</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-22 | ✅ Safe |
| CPH2609_15.0.0.870(EX01)<br><details><summary>OTA Seed</summary><code>CPH2609_11.C.48_1480_202509281426</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2609_15.0.0.600(EX01)<br><details><summary>OTA Seed</summary><code>CPH2609_11.C.33_1330_202502131503</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2609_14.0.0.832(EX01)<br><details><summary>OTA Seed</summary><code>CPH2609_11.A.77_0770_202409191404</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2609_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>dca33e27ebb50bc2a6f57e1b80196e59</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-29 | ✅ Safe |
| CPH2609_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>07581354c672796a8b4bcdc1e6d18855</code></details><br><details><summary>OTA Seed</summary><code>CPH2609_11.F.32_2320_202607172245</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2609_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>87ad2458dc4ac3e281c841844dca3125</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-16 | ✅ Safe |
| CPH2609_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>0266e6140064061e0596996a7a56ea70</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| CPH2609_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>3bf4f77014c7ecc56da8c34b8e2da4a8</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-24 | ✅ Safe |
| CPH2609_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>6ad8b8c67ad8500b573df241254fcdd6</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-11 | ✅ Safe |
| CPH2609_15.0.0.870(EX01)<br><details><summary>OTA Seed</summary><code>CPH2609_11.C.48_1480_202509281426</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2609_15.0.0.600(EX01)<br><details><summary>OTA Seed</summary><code>CPH2609_11.C.33_1330_202502131503</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2609_14.0.0.832(EX01)<br><details><summary>OTA Seed</summary><code>CPH2609_11.A.77_0770_202409191404</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2585_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>4fb11289c02f84115ea6cc20f6454bff</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-16 | ✅ Safe |
| CPH2585_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>708b6d14f4bdbd695dac3300142fbf3a</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-20 | ✅ Safe |
| CPH2585_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>8b5e3bb7baea261107bce1f74df5651a</code></details><br><details><summary>OTA Seed</summary><code>CPH2585_11.F.32_2320_202607172244</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2585_16.0.5.1001(EX01)<br><details><summary>MD5</summary><code>2b599cf5d3fe8b2e3854da6aed5b6d15</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-24 | ✅ Safe |
| CPH2585_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>bf4e0cccac0d0a2298689a1e5ce22dcf</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-13 | ✅ Safe |
| CPH2585_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>7fd4af4985f528027f5194c152243172</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-12 | ✅ Safe |
| CPH2585_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>febde3a798251dc6ce1c3d29d6f6cb9e</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-14 | ✅ Safe |
| CPH2585_16.0.2.400(EX01)<br><details><summary>OTA Seed</summary><code>CPH2585_11.F.26_2260_202512180123</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2585_16.0.1.300(EX01)<br><details><summary>OTA Seed</summary><code>CPH2585_11.F.25_2250_202511171908</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2585_15.0.0.870(EX01)<br><details><summary>OTA Seed</summary><code>CPH2585_11.C.48_1480_202509281425</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2585_15.0.0.600(EX01)<br><details><summary>OTA Seed</summary><code>CPH2585_11.C.33_1330_202502131502</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2585_14.0.0.832(EX01)<br><details><summary>OTA Seed</summary><code>CPH2585_11.A.77_0770_202409191405</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2611_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f9a87d4ba34687bfdf8c66274a81edfc</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2611_14.0.0.701(EX01)<br><details><summary>MD5</summary><code>a16a2f0dbbd5eeaff10041299f4d1508</code></details><br><details><summary>OTA Seed</summary><code>CPH2611_11.A.65_0650_202404240231</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 11

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2449 | CPH2449_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>14d71951cc6f8db3618106e3da5ebc54</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.J.11_4110_202612032034</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | CPH2449 | CPH2449_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>f560b16e973c85ba0877bbd76234e6ce</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.J.11_4110_202612032034</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2447 | CPH2447_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>cc172536c959f27e858c9a6a3f2c0893</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.J.11_4110_202612032033</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | CPH2451 | CPH2451_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>fbe512155399ea642b2cfc3b84b46c0e</code></details><br><details><summary>OTA Seed</summary><code>CPH2451_11.H.17_3170_202611170007</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2449_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>346a3349b4d31b5c8a14de6b0eb23b6d</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.17_3170_202611170008</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2449_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>324b3fb14f3969f38978739bae48fb57</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.16_3160_202609101959</code></details> | 0 | Major: 2, Minor: 0 | 2026-10-28 | ✅ Safe |
| CPH2449_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>2989f602832ec78246156589950fdf2d</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.15_3150_202607172114</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2449_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>5ec4120c2e67fb401b7d887988e8b9b0</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.13_3130_202605081226</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-27 | ✅ Safe |
| CPH2449_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>d7f049726ca288960f64cc2fe21a278b</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| CPH2449_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>8744bb0bfc9b3bc5e02bf0c3ad0d8352</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.11_3110_202601281935</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2449_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>b5745266807941dfbd1740eb4d81b26c</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.09_3090_202512180027</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2449_15.0.0.862(EX01)<br><details><summary>MD5</summary><code>54cc417e44e221c6960e4a6446c56cd0</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.F.75_2750_202510060041</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2449_15.0.0.600(EX01)<br><details><summary>MD5</summary><code>419b9c2222c3db98dd3dab2092b071ea</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.F.27_2270_202502182233</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-04 | ✅ Safe |
| CPH2449_14.0.0.833(EX01)<br><details><summary>MD5</summary><code>b9d025ed11a63e79b8a27120f528bcd5</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.C.60_1600_202410241807</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2449_14.0.0.304(EX01)<br><details><summary>MD5</summary><code>e698b0fa87d61c1b081abe119c52fb86</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.C.48_1480_202312122101</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |
| CPH2449_13.1.0.596(EX01)<br><details><summary>OTA Seed</summary><code>CPH2449_11.A.27_0270_202310120928</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2449_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>860d61d87b234ce72246ca7be7bf22f8</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.17_3170_202611170008</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2449_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>773328d0982fd4576d00caf0efe17b40</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.16_3160_202609101959</code></details> | 0 | Major: 2, Minor: 0 | 2026-10-28 | ✅ Safe |
| CPH2449_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>15e2d68a9e5324ee838a38b97052a105</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.15_3150_202607172114</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2449_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>c54333bf7dabad17649dbea39fb56fd6</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.13_3130_202605081226</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-27 | ✅ Safe |
| CPH2449_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>5d8b993a4940e0e315053b2c126c851e</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| CPH2449_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>9db981106445969885335a2d35cfda5f</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.11_3110_202601281935</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2449_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>7f3b8a402aaba42654f4b23aa3065120</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |
| CPH2449_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>3a0e1f9b1288270b6a9339d36e91012b</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.H.09_3090_202512180027</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2449_15.0.0.862(EX01)<br><details><summary>MD5</summary><code>005720cd3a7ed022c504ea46aa08b108</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.F.75_2750_202510060041</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2449_15.0.0.600(EX01)<br><details><summary>MD5</summary><code>34bbda6b42e72c2e9e536087355df1ae</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.F.27_2270_202502182233</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2449_14.0.0.833(EX01)<br><details><summary>MD5</summary><code>c3e9d3216214792f7106adf6f72d5f4c</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.C.60_1600_202410241807</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2449_14.0.0.304(EX01)<br><details><summary>MD5</summary><code>c1f0435152c274076284d579f94b3427</code></details><br><details><summary>OTA Seed</summary><code>CPH2449_11.C.48_1480_202312122101</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2449_13.1.0.596(EX01)<br><details><summary>OTA Seed</summary><code>CPH2449_11.A.27_0270_202310120928</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2447_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>fd73fe2e58cf53d90e853786c8a7b961</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.17_3170_202611170007</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2447_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>a5d16a45776326084cb069ebe92082eb</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.16_3160_202609101958</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2447_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>abd92f7936e783edf34499cf52c77857</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.15_3150_202607172116</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2447_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>d2c6f81214c200eb98e29e6918ecd136</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.13_3130_202605081227</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-22 | ✅ Safe |
| CPH2447_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>d8c3b0ea8b41f132e45951a5a586e4dc</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.12_3120_202604101720</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-13 | ✅ Safe |
| CPH2447_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>f98c5382db9a4486355e5fa4e7979abd</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.11_3110_202601281934</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2447_16.0.2.400(EX01) | 0 | Major: 2, Minor: 0 | 2026-02-04 | ✅ Safe |
| CPH2447_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>642d05f8e9f90941d039053fb2ef9a20</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.H.08_3080_202511181656</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2447_15.0.0.862(EX01)<br><details><summary>MD5</summary><code>c0debf3a37dea71b0155a97781de08b4</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.F.75_2750_202510060040</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2447_15.0.0.600(EX01)<br><details><summary>MD5</summary><code>4cc0d301bd86dd3ff0713e5fade8eaf7</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.F.27_2270_202502182232</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2447_14.0.0.833(EX01)<br><details><summary>MD5</summary><code>5339aa54232836e9f81f5b09304ca784</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.C.60_1600_202410241806</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-13 | ✅ Safe |
| CPH2447_14.0.0.304(EX01)<br><details><summary>MD5</summary><code>14942843ae7c515bce8f829008806095</code></details><br><details><summary>OTA Seed</summary><code>CPH2447_11.C.48_1480_202312122100</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-04 | ✅ Safe |
| CPH2447_13.1.0.596(EX01)<br><details><summary>OTA Seed</summary><code>CPH2447_11.A.27_0270_202310120940</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2451_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a1a50104b53bcf788c5dab00ecf17343</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-09 | ✅ Safe |
| CPH2451_15.0.0.800(EX01)<br><details><summary>MD5</summary><code>6cf186b46c64e0e0f81ce44f9df02689</code></details><br><details><summary>OTA Seed</summary><code>CPH2451_11.F.29_2290_202504251526</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 11R

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| India | CPH2487 | CPH2487_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>97b1d04b1aa5c7270e75a7a8b39ff893</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.H.60_3600_202611030149</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2487_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>e55860b7e3b8384f282736e778ae2022</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.H.59_3590_202609011747</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2487_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>9a4718884cbf61a17791b0fb030e3b99</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.H.58_3580_202607171727</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2487_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>2ca008bcb199ed68c71cde3a145be24c</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.H.56_3560_202605131818</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2487_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>be9da74a7e6549b50b667f9420d1df84</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-22 | ✅ Safe |
| CPH2487_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>d81040f0f7c1ce65b89094847abbec6a</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-09 | ✅ Safe |
| CPH2487_15.0.0.870(EX01)<br><details><summary>MD5</summary><code>ab372586fbb439bad1e8cfa19dfee40f</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.F.47_2470_202511061238</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2487_15.0.0.601(EX01)<br><details><summary>MD5</summary><code>ca359a0253ba4d590b38bbc44dd55607</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.F.35_2350_202501261434</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2487_14.0.0.810(EX01)<br><details><summary>MD5</summary><code>41257dd6ab4cd746d7855c6b320c2285</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.C.59_1590_202412031154</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-04 | ✅ Safe |
| CPH2487_14.0.0.300(EX01)<br><details><summary>MD5</summary><code>0dce73db5e8c7278656b99d41c3c8a81</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.C.35_1350_202401122228</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-10 | ✅ Safe |
| CPH2487_13.1.0.583(EX01)<br><details><summary>MD5</summary><code>fd77cd0cde25bb7e0ad3718ab286e963</code></details><br><details><summary>OTA Seed</summary><code>CPH2487_11.A.44_0440_202311131502</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-10 | ✅ Safe |

</details>


---

### OnePlus 10 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | NE2213 | NE2213_16.0.3.530(EX01)<br><details><summary>MD5</summary><code>63eaf2e1411c43a50b10bb95c2cbf5a6</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.J.94_4940_202606122010</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | NE2213 | NE2213_16.0.3.530(EX01)<br><details><summary>MD5</summary><code>99740e725992488be490b2686c0bddc6</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.J.94_4940_202606122010</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | NE2211 | NE2211_16.0.3.530(EX01)<br><details><summary>MD5</summary><code>88e0e6108203a30e4c5ad43319e67e37</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.J.94_4940_202606122011</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | NE2215 | NE2215_15.0.0.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>d6c7913b2ae5dc9e4d7d9d619c0d5217</code></details><br><details><summary>OTA Seed</summary><code>NE2215_11.H.88_3880_202511060041</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| China | NE2210 | NE2210_16.0.3.530(CN01)<br><details><summary>MD5</summary><code>53e8751e9ce8ad0f1a1fafa289ee53ac</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.J.94_4940_202606031902</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| NE2213_16.0.3.520(EX01)<br><details><summary>MD5</summary><code>adb64bb0101e46c2428c0387ba49060d</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.J.93_4930_202603032238</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| NE2213_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>442a1ffc6ab53fdcafb05e4b555a7c31</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-30 | ✅ Safe |
| NE2213_15.0.0.1302(EX01)<br><details><summary>MD5</summary><code>4f4678dc3a6898a2c76745886fa79313</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.H.88_3880_202511060042</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| NE2213_15.0.0.700(EX01)<br><details><summary>MD5</summary><code>9544be7ad28064a120da7c8ccd6290be</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.H.84_3840_202503211551</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |
| NE2213_14.0.0.940(EX01)<br><details><summary>MD5</summary><code>6fd2cf03a80a55fe4337a754f76d16a8</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.F.79_2790_202412202229</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| NE2213_14.0.0.500(EX01)<br><details><summary>MD5</summary><code>0a219c952c05649ac12dc46934bfc697</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| NE2213_14.0.0.202(EX01)<br><details><summary>MD5</summary><code>2cd47fb517e2d0869da9daab7a673ce4</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.F.65_2650_202311282239</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-13 | ✅ Safe |
| NE2213_13.1.0.597(EX01)<br><details><summary>MD5</summary><code>c4d883a698e3f1de8a8a6392fd5c36ba</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.C.60_1600_202310112229</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| NE2213_11_C.26<br><details><summary>OTA Seed</summary><code>NE2213_11.A.26_1260_202301101950</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| NE2213_11_A.17<br><details><summary>OTA Seed</summary><code>NE2213_11.A.17_0170_202209131500</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| NE2213_16.0.3.520(EX01)<br><details><summary>MD5</summary><code>6f11cb2e7b9ad8ca103927d558605da5</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.J.93_4930_202603032238</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| NE2213_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>0602a2e727fc048cf73ad53577013a9a</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-01 | ✅ Safe |
| NE2213_15.0.0.1302(EX01)<br><details><summary>MD5</summary><code>5daffaee08f4eeb3062b09b887aaa8c9</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.H.88_3880_202511060042</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-26 | ✅ Safe |
| NE2213_15.0.0.700(EX01)<br><details><summary>MD5</summary><code>ee4d7ff2fde85bfff044267251a1e204</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.H.84_3840_202503211551</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| NE2213_14.0.0.940(EX01)<br><details><summary>MD5</summary><code>594bf98e18eafe719715a1441eece196</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.F.79_2790_202412202229</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-11 | ✅ Safe |
| NE2213_14.0.0.402(EX01)<br><details><summary>MD5</summary><code>d8750ca653d212843cb40c8292e1eb70</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| NE2213_14.0.0.202(EX01)<br><details><summary>MD5</summary><code>4054362ce373912e3c815bd0203504f0</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.F.65_2650_202311282239</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| NE2213_13.1.0.597(EX01)<br><details><summary>MD5</summary><code>48c7cc94e62946762e71b32f7f264f26</code></details><br><details><summary>OTA Seed</summary><code>NE2213_11.C.60_1600_202310112229</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |
| NE2213_11_C.26<br><details><summary>OTA Seed</summary><code>NE2213_11.A.26_1260_202301101950</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| NE2213_11_A.17<br><details><summary>OTA Seed</summary><code>NE2213_11.A.17_0170_202209131500</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| NE2211_16.0.3.520(EX01)<br><details><summary>MD5</summary><code>46f577fb0b2656d629b5993c3a7762e3</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.J.93_4930_202603032239</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| NE2211_16.0.3.510(EX01)<br><details><summary>MD5</summary><code>6789b9fa5b12cea96885ed118c29cf7b</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-17 | ✅ Safe |
| NE2211_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>c55ab503dde1551ecd950c06b01dae79</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.J.91_4910_202601172258</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| NE2211_15.0.0.1302(EX01)<br><details><summary>MD5</summary><code>7ff5b88637be13d09bae0b4fa1c7cf99</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.H.88_3880_202511060041</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |
| NE2211_15.0.0.700(EX01)<br><details><summary>MD5</summary><code>2b63361c7ace205d733e9d7d1847b79e</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.H.84_3840_202503211550</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-11 | ✅ Safe |
| NE2211_14.0.0.940(EX01)<br><details><summary>MD5</summary><code>e80f3c13212f59565f7d325c0545bfbb</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.F.79_2790_202412202228</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-10 | ✅ Safe |
| NE2211_14.0.0.500(EX01)<br><details><summary>MD5</summary><code>ba2bc492a059033a1bbc5ac30cdea645</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| NE2211_14.0.0.300(EX01)<br><details><summary>MD5</summary><code>6a3d5f4f7b52ef32358820b4adaa3b6c</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.F.66_2660_202401032257</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| NE2211_13.1.0.597(EX01)<br><details><summary>MD5</summary><code>ca20a2980bb18361683843489f26c07a</code></details><br><details><summary>OTA Seed</summary><code>NE2211_11.C.60_1600_202310112228</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-16 | ✅ Safe |
| NE2211_11_C.30<br><details><summary>OTA Seed</summary><code>NE2211_11.C.30_1300_202303210951</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| NE2215_15.0.0.401(EX01)<br><details><summary>MD5</summary><code>203d379328732fae89f3134e3b808304</code></details><br><details><summary>OTA Seed</summary><code>NE2215_11.H.82_3820_202501070153</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| NE2210_16.0.3.520(CN01)<br><details><summary>MD5</summary><code>15182e9d311e30866a5a5c0f526193cf</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.J.93_4930_202603182256</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-13 | ✅ Safe |
| NE2210_15.0.0.1301(CN01)<br><details><summary>MD5</summary><code>d1b71c63550e15270a3580cf7220e927</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.H.88_3880_202510171156</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| NE2210_15.0.0.1202(CN01)<br><details><summary>MD5</summary><code>851094bc9f6829aae556cb124ae35a55</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.H.87_3870_202508291254</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| NE2210_15.0.0.700(CN01)<br><details><summary>MD5</summary><code>83bfd50e3b49ebc8c73a3fa7f7ddae50</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.H.84_3840_202503210240</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |
| NE2210_14.0.0.940(CN01)<br><details><summary>MD5</summary><code>58d3a22b4a1e05194d5ce7374fe58282</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.F.80_2800_202412131718</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| NE2210_14.0.0.300(CN01)<br><details><summary>MD5</summary><code>2f8b4435bd0db699fbce689846ed46ae</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.F.66_2660_202312261622</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-26 | ✅ Safe |
| NE2210_13.1.0.196(CN01)<br><details><summary>MD5</summary><code>a53769ecbd653bfb2394a78d80c790a2</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.C.62_1620_202310112212</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| NE2210_11_C.26<br><details><summary>MD5</summary><code>a96a340d112d5d8befdf43d3f6c8bb05</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.C.26_1260_202301032128</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| NE2210_11_A.19<br><details><summary>MD5</summary><code>d518184a8ce3bd6123cc5e5e4c6c1752</code></details><br><details><summary>OTA Seed</summary><code>NE2210_11.A.19_0190_202210202243</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus 10T

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2415 | CPH2415_15.0.0.1901(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>abeab693d8abf7c269cc8caccc06afc4</code></details><br><details><summary>OTA Seed</summary><code>CPH2415_11.H.85_3850_202606171345</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | CPH2415 | CPH2415_15.0.0.1901(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>49c43c8edada1f1ab28f418b79deb9b9</code></details><br><details><summary>OTA Seed</summary><code>CPH2415_11.H.85_3850_202606171345</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2413 | CPH2413_15.0.0.1901(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>6ab0a7625459b952826b9adad4dd1aab</code></details><br><details><summary>OTA Seed</summary><code>CPH2413_11.H.85_3850_202606171344</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| North America | CPH2417 | CPH2417_15.0.0.1603(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>edfa7fa9d888399b2149617dbdcb9e70</code></details><br><details><summary>OTA Seed</summary><code>CPH2417_11.H.83_3830_202601271336</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2415_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>7beadfae889b02cf844190b712dca966</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-07 | ✅ Safe |
| CPH2415_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>f13eab2d1a00aa9179e0e5e1e04b7d4c</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-25 | ✅ Safe |
| CPH2415_15.0.0.1601(EX01)<br><details><summary>MD5</summary><code>98462c7099333250b1ec2f168af822ce</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-08 | ✅ Safe |
| CPH2415_15.0.0.700(EX01)<br><details><summary>MD5</summary><code>a64fed2576347ece7c224a39eb675509</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2415_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>8672b11cb8d08e1b827745957baeb9d3</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-07 | ✅ Safe |
| CPH2415_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>7789c263157952e4b85a1dc505771a5a</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-21 | ✅ Safe |
| CPH2415_15.0.0.1601(EX01)<br><details><summary>MD5</summary><code>ae910e6219c0b40dfe8127768b1c9cdb</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-08 | ✅ Safe |
| CPH2415_15.0.0.700(EX01)<br><details><summary>MD5</summary><code>c3c01802a27eaebe69a76dc03066c0e4</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2413_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>1999fd17ccd05c608406d2b5da4706bb</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-01 | ✅ Safe |
| CPH2413_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>f2f49f81fdec15884d9b6df3f8018d4b</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-24 | ✅ Safe |
| CPH2413_15.0.0.1601(EX01) | 0 | Major: 2, Minor: 0 | 2026-02-05 | ✅ Safe |
| CPH2413_15.0.0.700(EX01)<br><details><summary>MD5</summary><code>1a8f7ad9d729ca7868003c3f39920af5</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2413_13.1.0.587(EX01)<br><details><summary>MD5</summary><code>0832b5e46c144562813d25a14e757a7f</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-04 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2417_13.1.0.587(EX01)<br><details><summary>MD5</summary><code>c0fe595ca50e4db92c009f49273c5c9a</code></details><br><details><summary>OTA Seed</summary><code>CPH2417_11.C.46_1460_202310091501</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 9 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | LE2123 | LE2123_14.0.0.1902(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>061c5b747ad43ae02c67dc7a4c2e1fea</code></details><br><details><summary>OTA Seed</summary><code>LE2123_11.H.29_3290_202510271429</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | LE2121 | LE2121_14.0.0.1902(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a4fc484ec5d6a6cb94991f4067a547e0</code></details><br><details><summary>OTA Seed</summary><code>LE2121_11.H.29_3290_202510271346</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| North America | LE2125 | LE2125_14.0.0.1902(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>2cefb4bd8f1b39bcc313346ff35a2b92</code></details><br><details><summary>OTA Seed</summary><code>LE2125_11.H.29_3290_202510271432</code></details> | **0** | Major: 0, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| LE2123_13.1.0.593(EX01)<br><details><summary>MD5</summary><code>835f34962cce411431a8b753c4e22958</code></details> | 0 | Major: 0, Minor: 120 | 2026-09-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| LE2121_13.1.0.593(EX01)<br><details><summary>MD5</summary><code>d7cc6666973abb056d5f9937f026bd3c</code></details> | 0 | Major: 0, Minor: 120 | 2026-09-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| LE2125_11_F.30<br><details><summary>MD5</summary><code>b08d06b5f340ccb6c2a5e58c3cd51218</code></details><br><details><summary>OTA Seed</summary><code>LE2125_11.F.30_2300_202310241403</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 9

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | LE2113 | LE2113_14.0.0.1902(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3cd5258a453391d7642e79415d819c4e</code></details><br><details><summary>OTA Seed</summary><code>LE2113_11.H.29_3290_202510271424</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | LE2111 | LE2111_14.0.0.1902(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>44a29ad56320f9863647cb8efbae22fa</code></details><br><details><summary>OTA Seed</summary><code>LE2111_11.H.29_3290_202510271347</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| North America | LE2115 | LE2115_14.0.0.1902(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>d4eae70a130e6e2d8eaaa1ec80ac0822</code></details><br><details><summary>OTA Seed</summary><code>LE2115_11.H.29_3290_202510271426</code></details> | **0** | Major: 0, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| LE2113_13.1.0.593(EX01)<br><details><summary>MD5</summary><code>72470ed813bb1b2eb9a3a3f465196228</code></details> | 0 | Major: 0, Minor: 120 | 2026-09-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| LE2111_13.1.0.593(EX01)<br><details><summary>MD5</summary><code>6b8d817bd4b9786a906af4981aa09dc7</code></details> | 0 | Major: 0, Minor: 120 | 2026-09-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| LE2115_13.1.0.592(EX01)<br><details><summary>MD5</summary><code>7f497eba018cba18d4a57c720a2120eb</code></details><br><details><summary>OTA Seed</summary><code>LE2115_11.F.30_2300_202311031509</code></details> | 0 | Major: 0, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 9RT

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| India | MT2111 | MT2111_14.0.0.2702(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>be03c68c3d8633ede011d95c0821a4cb</code></details><br><details><summary>OTA Seed</summary><code>MT2111_11.H.26_3260_202601091812</code></details> | **?** | Major: 0, Minor: 120 | 2027-01-02 | ⚠️ Undetectable ARB |

---

### OnePlus 8T

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | KB2003 | KB2003_14.0.0.1311(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>69dc34105a36e1807ccf64346dd41f91</code></details><br><details><summary>OTA Seed</summary><code>KB2003_11.H.27_3270_202509301526</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| North America | KB2005 | KB2005_14.0.0.603(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>87d85da1c6f67561034d2f712350a774</code></details><br><details><summary>OTA Seed</summary><code>KB2005_11.H.26_3260_202409291636</code></details> | **?** | Major: -1, Minor: -1 | 2027-01-02 | ❓ Unknown |

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| KB2005_11_F.67<br><details><summary>MD5</summary><code>68134307caa39d9f0f07cbb107619dee</code></details><br><details><summary>OTA Seed</summary><code>KB2005_11.F.67_2670_202306131758</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-30 | ✅ Safe |
| KB2005_11_H.26 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>87d85da1c6f67561034d2f712350a774</code></details><br><details><summary>OTA Seed</summary><code>KB2005_11.H.26_3260_202409291636</code></details> | ? | Major: 0, Minor: 0 | 2026-12-31 | ❓ Unknown |

</details>


---

### OnePlus 8 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | IN2023 | IN2023_13.1.0.591(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>c91ce7dba7fb398f13808cf31852161d</code></details><br><details><summary>OTA Seed</summary><code>IN2023_11.F.74_2740_202510111735</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | IN2021 | IN2021_13.1.0.590(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3a43d35413864a078c58e020f378edb1</code></details><br><details><summary>OTA Seed</summary><code>IN2021_11.F.73_2730_202406060047</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| North America | IN2025 | IN2025_13.1.0.590(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b09f406cd9375319e36908e7d43e3c3b</code></details><br><details><summary>OTA Seed</summary><code>IN2025_11.F.73_2730_202406112248</code></details> | **?** | Major: -1, Minor: -1 | 2027-01-02 | ❓ Unknown |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| IN2023_13.1.0.590(EX01)<br><details><summary>MD5</summary><code>2c929877e9643a9f37d548ad7debe4b3</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-27 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| IN2025_11_F.73 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b09f406cd9375319e36908e7d43e3c3b</code></details><br><details><summary>OTA Seed</summary><code>IN2025_11.F.73_2730_202406112248</code></details> | ? | Major: 0, Minor: 0 | 2026-12-31 | ❓ Unknown |
| IN2025_11_F.67<br><details><summary>MD5</summary><code>9262c4d8d4591ac891d13bf2e3bc9c04</code></details><br><details><summary>OTA Seed</summary><code>IN2025_11.F.67_2670_202306141208</code></details> | 0 | Major: 0, Minor: 0 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus 8

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | IN2013 | IN2013_13.1.0.593(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>9e89ae10933c6554a1d801de90f53a89</code></details><br><details><summary>OTA Seed</summary><code>IN2013_11.F.75_2750_202511041637</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | IN2011 | IN2011_13.1.0.590(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>383d118727008cc58049a01358b658a9</code></details><br><details><summary>OTA Seed</summary><code>IN2011_11.F.73_2730_202406060046</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| North America | IN2015 | IN2015_13.1.0.593(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>490322d1aabe9feea3d68b88433ae61b</code></details><br><details><summary>OTA Seed</summary><code>IN2015_11.F.75_2750_202511041649</code></details> | **?** | Major: -1, Minor: -1 | 2027-01-02 | ❓ Unknown |

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| IN2015_11_F.67<br><details><summary>MD5</summary><code>38f9e3ee0be3b595e5b3f4ccf244aca0</code></details><br><details><summary>OTA Seed</summary><code>IN2015_11.F.67_2670_202306141209</code></details> | ? | Major: -1, Minor: -1 | 2026-12-30 | ❓ Unknown |

</details>


---

### OnePlus 7T Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | HD1913 | HD1917_11_F.22<br><details><summary>MD5</summary><code>8a679edbc0762f42a23cb2b4ebe64b01</code></details><br><details><summary>OTA Seed</summary><code>HD1917_11.F.22_3220_202303231815</code></details> | **0** | Major: 0, Minor: 120 | 2026-12-31 | ✅ Safe |
| Europe | HD1913 | HD1913_11_F.22 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>e6681e6d8c0e0e903c514bd5f29b8c7a</code></details><br><details><summary>OTA Seed</summary><code>HD1913_11.F.22_3220_202303231820</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | HD1911 | HD1911_11_F.22 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>0a0b3998b98780cd0601ffe279f5557b</code></details><br><details><summary>OTA Seed</summary><code>HD1911_11.F.22_3220_202303231815</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

---

### OnePlus 7T

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | HD1903 | HD1905_11_F.22 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>87a2d003e867c131ff0d0b5829f9d91a</code></details><br><details><summary>OTA Seed</summary><code>HD1905_11.F.22_3220_202303231811</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Europe | HD1903 | HD1903_11_F.22 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>99859fc81c76b95480ff917f37002b46</code></details><br><details><summary>OTA Seed</summary><code>HD1903_11.F.22_3220_202303231808</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | HD1901 | HD1901_11_F.22 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3ea133cbfd69f0f7027ce3991290d4e4</code></details><br><details><summary>OTA Seed</summary><code>HD1901_11.F.22_3220_202303231811</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

---

### OnePlus 7 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | GM1917 | GM1917_11_H.41<br><details><summary>MD5</summary><code>64453e8dcafa8680fc2d645b39ba4f21</code></details><br><details><summary>OTA Seed</summary><code>GM1917_11.H.41_4410_202303232056</code></details> | **0** | Major: 0, Minor: 120 | 2026-12-31 | ✅ Safe |
| Europe | GM1913 | GM1913_11_H.40 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>37b1bdaa30ddaa726e228764a2d6cac0</code></details><br><details><summary>OTA Seed</summary><code>GM1913_11.H.40_4400_202303231743</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | GM1911 | GM1911_11_H.40 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>33dac37728530166116a3e354d16fda6</code></details><br><details><summary>OTA Seed</summary><code>GM1911_11.H.40_4400_202303231738</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

---

### OnePlus 7

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | GM1905 | GM1905_11_H.41 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>49eb65dde1179f77ad92c5035a51c4ae</code></details><br><details><summary>OTA Seed</summary><code>GM1905_11.H.41_4410_202303231755</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Europe | GM1903 | GM1903_11_H.40 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>6bb15c264956576babcd5ded2eae55d0</code></details><br><details><summary>OTA Seed</summary><code>GM1903_11.H.40_4400_202303231750</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| India | GM1901 | GM1901_11_H.40 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>6f9dee08481935f0dde9e16a8d29b020</code></details><br><details><summary>OTA Seed</summary><code>GM1901_11.H.40_4400_202303231752</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

---

### OnePlus Nord CE6

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2807 | CPH2807_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>78415d7697cc10259caa49816e0182ef</code></details><br><details><summary>OTA Seed</summary><code>CPH2807_11.C.11_1110_202611041135</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| India | CPH2805 | CPH2805_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>d9e86a1905fb1eff1d5da9a9555f6418</code></details><br><details><summary>OTA Seed</summary><code>CPH2805_11.C.11_1110_202611041134</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2807_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>6f29ee004455f5cbac9fb9006f954542</code></details><br><details><summary>OTA Seed</summary><code>CPH2807_11.A.21_0210_202610081617</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| CPH2807_16.0.5.1101(EX01)<br><details><summary>MD5</summary><code>6c7234d99ae9b9efd4f7fc9638e1a59d</code></details><br><details><summary>OTA Seed</summary><code>CPH2807_11.A.20_0200_202607282227</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| CPH2807_16.0.5.1001(EX01)<br><details><summary>MD5</summary><code>e40eaf69bdbd96bd2b65ada8e4ea7f95</code></details><br><details><summary>OTA Seed</summary><code>CPH2807_11.A.18_0180_202606282120</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2805_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>b4431dc88515f65d0a4beb01d84e62e5</code></details><br><details><summary>OTA Seed</summary><code>CPH2805_11.A.21_0210_202610081616</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| CPH2805_16.0.5.1101(EX01)<br><details><summary>MD5</summary><code>82cd333de301dfb64e0143d367023965</code></details><br><details><summary>OTA Seed</summary><code>CPH2805_11.A.20_0200_202607282226</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |

</details>


---

### OnePlus Nord 6

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2795 | CPH2795_17.0.0.110(EX01)<br><details><summary>MD5</summary><code>5976d407920a5b9837aeeb21beb2e986</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.C.19_1190_202612121617</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2793 | CPH2793_17.0.0.110(EX01)<br><details><summary>MD5</summary><code>d9e30d9a6ffc784ef5aa19a719566cc0</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.C.19_1190_202612121616</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2795_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>da9445814fa46bd143b9b928eb012a26</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.C.13_1130_202611111816</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| CPH2795_16.0.5.1300(EX01)<br><details><summary>MD5</summary><code>e782d2512ec86e9eb4009e8f2735318a</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.A.23_0230_202610122111</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-27 | ✅ Safe |
| CPH2795_16.0.5.1200(EX01)<br><details><summary>MD5</summary><code>f8c056c2b3a30078cb075d34a4a7d27b</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.A.22_0220_202608072001</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2795_16.0.5.1000(EX01)<br><details><summary>MD5</summary><code>f0e18b986114a272fe3997826793f0da</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.A.21_0210_202606131711</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2795_16.0.5.901(EX01)<br><details><summary>MD5</summary><code>975298d2a1d4c43a8893b0909c9ff07d</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.A.20_0200_202605222022</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2795_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>216d050ba61dd08735ce101fe68f26f4</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.A.17_0170_202604202245</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2795_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>5ba3f5cd1ed9d4208d038c7811ffb3a2</code></details><br><details><summary>OTA Seed</summary><code>CPH2795_11.A.16_0160_202603242325</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-28 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2793_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>c3b6cddb76c3fff5cf695c58d39fa752</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.C.13_1130_202611111815</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2793_16.0.5.1300(EX01)<br><details><summary>MD5</summary><code>b418e789f745b84ee037ca44f4f32a15</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.A.23_0230_202610122110</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2793_16.0.5.1200(EX01)<br><details><summary>MD5</summary><code>aaea1aa12e925aedb5d0a97be21e9bf0</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.A.22_0220_202608072000</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2793_16.0.5.1000(EX01)<br><details><summary>MD5</summary><code>5b4905ed21df9b065f5a18a275d1fc83</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.A.21_0210_202606131710</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2793_16.0.5.901(EX01)<br><details><summary>MD5</summary><code>0a03056a6010d1bbfc876f8e0590e46d</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.A.20_0200_202605222024</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2793_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>c69e38c64e0a5cb3d6ebb81be977e068</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.A.17_0170_202604202244</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-28 | ✅ Safe |
| CPH2793_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>56285eae96225639455ced95c7228801</code></details><br><details><summary>OTA Seed</summary><code>CPH2793_11.A.16_0160_202603242324</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>


---

### OnePlus Nord 5

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2709 | CPH2709_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>0453db335cfd6407ea835758166dddc6</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.F.08_2080_202611271651</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| Europe | CPH2709 | CPH2709_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>d8a3f5dc538dc2c26e144a731e6f676b</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.26_1260_202611172139</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| India | CPH2707 | CPH2707_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>6561a3c4059d4d784580e2e41c9c9aaf</code></details><br><details><summary>OTA Seed</summary><code>CPH2707_11.F.08_2080_202611271650</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2709_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>694c78803d8f73a2047f0255924fef82</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.26_1260_202611172139</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2709_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>eb044e094fcbb937683ed8464156c967</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.25_1250_202610142245</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-24 | ✅ Safe |
| CPH2709_16.0.5.1201(EX01)<br><details><summary>MD5</summary><code>8704f6d3634aedb81bc88720a7f86e43</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.24_1240_202608051259</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2709_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>16502d986f9e32425c10097d126e0936</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.23_1230_202606010806</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2709_16.0.5.710(EX01)<br><details><summary>MD5</summary><code>0007c6da68a5fe81f3328362517b1552</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.21_1210_202604031903</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2709_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>1fa0ad252c46d6ccdc9699a4f331bbd4</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2709_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>215ac417ec05bafcd5d2c8afe8fa140f</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-28 | ✅ Safe |
| CPH2709_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>e897c75b850e4acbb9a6556d541bc3b7</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-22 | ✅ Safe |
| CPH2709_15.0.2.604(EX01)<br><details><summary>MD5</summary><code>e5d66cec7708b0178f31bd7b6c67c74a</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.A.32_0320_202511051123</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2709_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>b009144669546e8e07fe1db606dbec3e</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.25_1250_202610142245</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2709_16.0.5.1201(EX01)<br><details><summary>MD5</summary><code>032bcf41fc536e2d733968f1c5f56e8e</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-25 | ✅ Safe |
| CPH2709_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>1197aaa3eaf341c7fcae6b251346d315</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.23_1230_202606010806</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-08 | ✅ Safe |
| CPH2709_16.0.5.710(EX01)<br><details><summary>MD5</summary><code>fe7c98015d682710d8934ebadd6f8a50</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.21_1210_202604031903</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2709_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>d462744e077d08fab080ee7c54bbe2da</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2709_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>7988a8ec49273c093ed02b906deb20a1</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-28 | ✅ Safe |
| CPH2709_16.0.1.300(EX01)<br><details><summary>MD5</summary><code>1c641f0b3c40922ba9f736d54a957c8a</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.C.11_1110_202511120047</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2709_15.0.2.604(EX01)<br><details><summary>MD5</summary><code>07641d9d8bf4466472600f8ea8a083a0</code></details><br><details><summary>OTA Seed</summary><code>CPH2709_11.A.32_0320_202511051123</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2707_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>0a08fd5834434729c9fab6143d585947</code></details><br><details><summary>OTA Seed</summary><code>CPH2707_11.C.26_1260_202611172138</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-27 | ✅ Safe |
| CPH2707_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>5a7aece47ade5074e45b3b1c067883d7</code></details><br><details><summary>OTA Seed</summary><code>CPH2707_11.C.25_1250_202610142244</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-24 | ✅ Safe |
| CPH2707_16.0.5.1201(EX01)<br><details><summary>MD5</summary><code>53fc8f372873c69fdf9b40dc14452586</code></details><br><details><summary>OTA Seed</summary><code>CPH2707_11.C.24_1240_202608051258</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2707_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>feb0d9f702a59a262fbd288b1289db4b</code></details><br><details><summary>OTA Seed</summary><code>CPH2707_11.C.23_1230_202606010808</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2707_16.0.5.710(EX01)<br><details><summary>MD5</summary><code>ec123d1d3ca88e2f553ed2e4758fae79</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-05 | ✅ Safe |
| CPH2707_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>8a0c0fc15a64768dd40c6599197c5e46</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-16 | ✅ Safe |
| CPH2707_16.0.2.400(EX01)<br><details><summary>MD5</summary><code>3dcfeee921d76d936ed403304bd8179c</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-24 | ✅ Safe |

</details>


---

### OnePlus Nord 4

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2663 | CPH2663_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>c6d26b41c3ca75f64372d253042b455e</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.18_2180_202611132025</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Europe | CPH2663 | CPH2663_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>44c5539eb7898facff28e2c39222f8cb</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.18_2180_202611132025</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2661 | CPH2661_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>5e9ad416931b2a16b0fb193a51ca2e5d</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.18_2180_202611132024</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2663_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>7cfbc7c657d3f4a85cb133defdb89b3d</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.17_2170_202609082205</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2663_16.0.5.1001(EX01)<br><details><summary>MD5</summary><code>5ed1213da153417ef05aaedc851345dd</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.16_2160_202607011204</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2663_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>719bf704a10e3894ce2a5f95a124ab0e</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.15_2150_202605071353</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2663_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>e64b6607ccb5361937039a6e10f34483</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-19 | ✅ Safe |
| CPH2663_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>94c3d509d75d2cf2ef7ff546a19d12d2</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.12_2120_202601052124</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-25 | ✅ Safe |
| CPH2663_16.0.1.301(EX01)<br><details><summary>MD5</summary><code>48c0cb97cbfe448d50b8f730236c8019</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.10_2100_202511161402</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2663_15.0.0.401(EX01)<br><details><summary>MD5</summary><code>f35c38d521127a1cfb5be683711fa5db</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.C.23_1230_202412261251</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2663_14.1.0.605(EX01)<br><details><summary>MD5</summary><code>89d7e0f18fe0b145fc3ab2e3430a5fea</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.A.20_0200_202411122352</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2663_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>28dbf8796782675ee232ab6a3dfb9424</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.17_2170_202609082205</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-25 | ✅ Safe |
| CPH2663_16.0.5.1001(EX01)<br><details><summary>MD5</summary><code>4f65299c05bcf4e9c1201d85877db742</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.16_2160_202607011204</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2663_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>16accee17408f6ce7989bba97b0f5c27</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.15_2150_202605071353</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2663_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>75cb2c75c9f1c1c2c34515a6462b871a</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-19 | ✅ Safe |
| CPH2663_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>0fabc357b219c3f26b48c8a688f5f2eb</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.12_2120_202601052124</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-27 | ✅ Safe |
| CPH2663_16.0.1.301(EX01)<br><details><summary>MD5</summary><code>57c99d530f04ff66f78acbfce67fb509</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.10_2100_202511161402</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2663_15.0.0.1301(EX01)<br><details><summary>MD5</summary><code>fac4c9f584f53d2e05315a980ee2eded</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.C.33_1330_202510101909</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |
| CPH2663_15.0.0.401(EX01)<br><details><summary>MD5</summary><code>a2a5e83b73bc395eac686d6c6516ace8</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.C.23_1230_202412261251</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2663_14.1.0.605(EX01)<br><details><summary>MD5</summary><code>ec7efaa59e89c06a1e4f433f955235ac</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.A.20_0200_202411122352</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2661_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>d5109d5261caacb6c65a799fd5c91652</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.17_2170_202609082204</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-19 | ✅ Safe |
| CPH2661_16.0.5.1001(EX01)<br><details><summary>MD5</summary><code>0e1d8a680e0c7d1b9bac3e5aa427b85f</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.16_2160_202607011203</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2661_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>c3200117587fa160263dd46eff703992</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.15_2150_202605071352</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-09 | ✅ Safe |
| CPH2661_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>6352d9d637f01ddfb574d13c412c3cae</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-18 | ✅ Safe |
| CPH2661_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>f4d9b971fe52613b02edfe8225e86c95</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-23 | ✅ Safe |
| CPH2661_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>99f21627efd3fddd4b4ba184030f4319</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.12_2120_202601052123</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| CPH2661_16.0.1.301(EX01)<br><details><summary>MD5</summary><code>187c8af4dc17c391be140f384b52044e</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.10_2100_202511161403</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2661_15.0.0.401(EX01)<br><details><summary>MD5</summary><code>5974618c636bad07afbaf4cbbabe3646</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.C.23_1230_202412261250</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| CPH2661_14.1.0.603(EX01)<br><details><summary>MD5</summary><code>c951f7927e020df08932ba8aaf1db309</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.A.19_0190_202410091728</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-26 | ✅ Safe |

</details>


---

### OnePlus Nord CE 4 Lite

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2619 | CPH2621_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a34dabeed4a3f06e11304afc0ca8c0cb</code></details><br><details><summary>OTA Seed</summary><code>CPH2621_11.F.85_2850_202610312027</code></details> | **?** | Major: 0, Minor: 120 | 2027-01-02 | ⚠️ Undetectable ARB |
| Europe | CPH2619 | CPH2621_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>cd06ed8bae935a6cddd95d1432d93c3b</code></details><br><details><summary>OTA Seed</summary><code>CPH2621_11.F.85_2850_202610312027</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |
| India | CPH2619 | CPH2619_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7a72731b8d581d1130f2d0f85ebd2455</code></details><br><details><summary>OTA Seed</summary><code>CPH2619_11.F.85_2850_202610312026</code></details> | **?** | Major: 0, Minor: 120 | 2027-01-02 | ⚠️ Undetectable ARB |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2621_16.0.5.1300(EX01)<br><details><summary>MD5</summary><code>977f6ab4a21eb1e76153c4a8cc473015</code></details> | ? | Major: 0, Minor: 120 | 2026-10-23 | ⚠️ Undetectable ARB |
| CPH2621_16.0.5.1200(EX01)<br><details><summary>MD5</summary><code>8b3d62a39de291c3dafd1a275dc953d2</code></details><br><details><summary>OTA Seed</summary><code>CPH2621_11.F.83_2830_202608082003</code></details> | ? | Major: 0, Minor: 120 | 2026-12-31 | ⚠️ Undetectable ARB |
| CPH2621_16.0.5.1000(EX01)<br><details><summary>MD5</summary><code>a67530e256b5bde05acf4219933e596d</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2621_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>6ea9eca5a8345f8c9cde05a84205210b</code></details> | ? | Major: 0, Minor: 120 | 2026-06-29 | ⚠️ Undetectable ARB |
| CPH2621_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>b7c365069ec43d6ac385bcc54709ea07</code></details> | ? | Major: 0, Minor: 120 | 2026-04-17 | ⚠️ Undetectable ARB |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2621_16.0.5.1300(EX01)<br><details><summary>MD5</summary><code>edf6f63dede74e347048471e990570f3</code></details> | ? | Major: 0, Minor: 120 | 2026-10-28 | ⚠️ Undetectable ARB |
| CPH2621_16.0.5.1200(EX01)<br><details><summary>MD5</summary><code>95cf54500ecd486046e143f1e93ed156</code></details> | ? | Major: 0, Minor: 120 | 2026-09-09 | ⚠️ Undetectable ARB |
| CPH2621_16.0.5.1000(EX01)<br><details><summary>MD5</summary><code>1732947e93495edf76b8ac451c64867a</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2621_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>d4998f61e82317c5843c8d95b95f5a3a</code></details> | ? | Major: 0, Minor: 120 | 2026-06-29 | ⚠️ Undetectable ARB |
| CPH2621_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>7f747226ec77f81583f012f71a24a974</code></details> | ? | Major: 0, Minor: 120 | 2026-04-13 | ⚠️ Undetectable ARB |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2619_16.0.5.1300(EX01)<br><details><summary>MD5</summary><code>2d826a3c381b71d4dc335338280cf2e2</code></details> | ? | Major: 0, Minor: 120 | 2026-10-20 | ⚠️ Undetectable ARB |
| CPH2619_16.0.5.1200(EX01)<br><details><summary>MD5</summary><code>048602721a31aeff811c2cb7ac138c00</code></details><br><details><summary>OTA Seed</summary><code>CPH2619_11.F.83_2830_202608082002</code></details> | ? | Major: 0, Minor: 120 | 2026-12-31 | ⚠️ Undetectable ARB |
| CPH2619_16.0.5.1000(EX01)<br><details><summary>MD5</summary><code>0766f7c291155cfad42a3b4d08f1cc61</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2619_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>0dffbff8aa99af0be4b4a250f878b191</code></details> | ? | Major: 0, Minor: 120 | 2026-06-17 | ⚠️ Undetectable ARB |
| CPH2619_16.0.1.303(EX01)<br><details><summary>MD5</summary><code>317e7a25185b6acfa3188b188609d552</code></details> | ? | Major: 0, Minor: 120 | 2026-04-09 | ⚠️ Undetectable ARB |

</details>


---

### OnePlus Nord CE 4

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| India | CPH2613 | CPH2613_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>ceb960c8bc574a063ea7dd952f588eae</code></details><br><details><summary>OTA Seed</summary><code>CPH2613_11.F.27_2270_202611052116</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2613_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>d0102208bfb0f4ee79a1f9d82345f76d</code></details> | 0 | Major: 2, Minor: 0 | 2026-10-10 | ✅ Safe |
| CPH2613_16.0.5.1201(EX01)<br><details><summary>MD5</summary><code>fd7a535f1ebda437cdd48fee31d3ce82</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2613_16.0.5.1001(EX01)<br><details><summary>MD5</summary><code>d2b1b3a176c10d0042cb3e402d24a965</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2613_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>f08b3046c8ed7b7a6baf1e72d16d815f</code></details><br><details><summary>OTA Seed</summary><code>CPH2613_11.F.23_2230_202603231934</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2613_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>3990e7a5b3eb6dd87b82ab4ee9efebbd</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-31 | ✅ Safe |
| CPH2613_15.0.0.1301(EX01)<br><details><summary>OTA Seed</summary><code>CPH2613_11.C.26_1260_202510140100</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2613_15.0.0.600(EX01)<br><details><summary>OTA Seed</summary><code>CPH2613_11.C.22_1220_202502131942</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2613_14.0.1.708(EX01)<br><details><summary>OTA Seed</summary><code>CPH2613_11.A.37_0370_202409231318</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Nord CE 3

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| India | CPH2569 | CPH2569_15.0.0.2201(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>e9b788bc17d5b5286e4aa1bde3c7dfad</code></details><br><details><summary>OTA Seed</summary><code>CPH2569_11.F.51_2510_202612021750</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2569_15.0.0.2001(EX01)<br><details><summary>MD5</summary><code>aaeaae4bedf7d78dc92767f882ec1c9b</code></details> | ? | Major: 0, Minor: 120 | 2026-10-21 | ⚠️ Undetectable ARB |
| CPH2569_15.0.0.1902(EX01)<br><details><summary>MD5</summary><code>243631c13291e64994eb63bb97e2602b</code></details> | ? | Major: 0, Minor: 120 | 2026-08-11 | ⚠️ Undetectable ARB |
| CPH2569_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>cd2f0bef361c9c6cb241a95774ab06c5</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2569_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>c186c12de11fe371cba930c2184c9956</code></details> | ? | Major: 0, Minor: 120 | 2026-06-08 | ⚠️ Undetectable ARB |
| CPH2569_15.0.0.1604(EX01)<br><details><summary>MD5</summary><code>4182a58172f56cac990e1b3685113af7</code></details> | ? | Major: 0, Minor: 120 | 2026-05-12 | ⚠️ Undetectable ARB |
| CPH2569_14.0.0.300(EX01)<br><details><summary>MD5</summary><code>819f1e77dabf8a69536303855460c0d9</code></details> | 0 | Major: 0, Minor: 120 | 2026-09-10 | ✅ Safe |

</details>


---

### OnePlus Nord CE 3 Lite

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2465 | CPH2465_15.0.0.2200(EX01)<br><details><summary>MD5</summary><code>801b299b1322afbf0ae754414c05c2fd</code></details><br><details><summary>OTA Seed</summary><code>CPH2465_11.F.91_2910_202612031211</code></details> | **?** | Major: 0, Minor: 120 | 2026-12-30 | ⚠️ Undetectable ARB |
| Europe | CPH2465EEA | CPH2465_15.0.0.2200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>097ac247fe55f47f1f6bb4b10ca4fa18</code></details><br><details><summary>OTA Seed</summary><code>CPH2465_11.F.91_2910_202612031211</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |
| India | CPH2467 | CPH2467_15.0.0.2200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>35b7bd72d59108de2ef7bc61abd54e53</code></details><br><details><summary>OTA Seed</summary><code>CPH2467_11.F.91_2910_202612031210</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2465_15.0.0.2000(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>edcf3f91bfe2323a5707cbb6c07661b2</code></details><br><details><summary>OTA Seed</summary><code>CPH2465_11.F.90_2900_202609150120</code></details> | ? | Major: 0, Minor: 120 | 2027-01-02 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1910(EX01)<br><details><summary>MD5</summary><code>e6136575ac91e1bdc8ce39a7600b0ff7</code></details> | ? | Major: 0, Minor: 120 | 2026-09-01 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1810(EX01)<br><details><summary>MD5</summary><code>1b08a7373453ff410e89698ec1629089</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>896bcc834f23fb5b29a68af89628a281</code></details> | ? | Major: 0, Minor: 120 | 2026-05-25 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>72d0c27bdc608978592e04cdce62b016</code></details> | ? | Major: 0, Minor: 120 | 2026-03-25 | ⚠️ Undetectable ARB |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2465_15.0.0.2000(EX01)<br><details><summary>MD5</summary><code>86dcd59c10bf860c11b7019e6a036cb9</code></details> | ? | Major: 0, Minor: 120 | 2026-10-20 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1910(EX01)<br><details><summary>MD5</summary><code>dcdc65b911742bd3bf5bf07e614bcd72</code></details> | ? | Major: 0, Minor: 120 | 2026-09-09 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1810(EX01)<br><details><summary>MD5</summary><code>aeaff8dc5364d51bbd6ec5455ff2d038</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>431b6e97ef2d135b41b3f5a1816bd484</code></details> | ? | Major: 0, Minor: 120 | 2026-05-28 | ⚠️ Undetectable ARB |
| CPH2465_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>b08db09891b432a2ef4648888803668a</code></details> | ? | Major: 0, Minor: 120 | 2026-03-25 | ⚠️ Undetectable ARB |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2467_15.0.0.2000(EX01)<br><details><summary>MD5</summary><code>51a6e665d1533fffc8c28e551fb8191d</code></details> | ? | Major: 0, Minor: 120 | 2026-10-08 | ⚠️ Undetectable ARB |
| CPH2467_15.0.0.1910(EX01)<br><details><summary>MD5</summary><code>05e595476654d5cd3bf0e23007f460f2</code></details> | ? | Major: 0, Minor: 120 | 2026-08-03 | ⚠️ Undetectable ARB |
| CPH2467_15.0.0.1900(EX01)<br><details><summary>MD5</summary><code>7b708d145fda9722c7b62c4260516662</code></details> | ? | Major: 0, Minor: 120 | 2026-07-27 | ⚠️ Undetectable ARB |
| CPH2467_15.0.0.1810(EX01)<br><details><summary>MD5</summary><code>e7c3ef3766eb129e5735e49124051886</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2467_15.0.0.1800(EX01)<br><details><summary>MD5</summary><code>8726ea7cfe6acb09a6c31ac8a0e82679</code></details> | ? | Major: 0, Minor: 120 | 2026-05-19 | ⚠️ Undetectable ARB |
| CPH2467_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>479a7a4ead369db901314969f4728b37</code></details> | ? | Major: 0, Minor: 120 | 2026-03-20 | ⚠️ Undetectable ARB |
| CPH2467_14.0.0.201(EX01)<br><details><summary>MD5</summary><code>1f2420ba594f9354c87339d8497a9807</code></details> | 0 | Major: 0, Minor: 120 | 2026-09-16 | ✅ Safe |

</details>


---

### OnePlus Nord CE 2 Lite

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | CPH2409 | CPH2409_14.0.0.3100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>20f467bdab23d7163a41078f9a91e6fa</code></details><br><details><summary>OTA Seed</summary><code>CPH2409_11.F.83_2830_202611131815</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |
| Europe | CPH2409EEA | CPH2409_14.0.0.3100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>6024feaefe2fd25ef7398ebb201cff9d</code></details><br><details><summary>OTA Seed</summary><code>CPH2409_11.F.83_2830_202611131815</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |
| India | CPH2381 | CPH2381_14.0.0.3100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>4f78389b659d9c6e4c4ca8f9c6d86f92</code></details><br><details><summary>OTA Seed</summary><code>CPH2381_11.F.83_2830_202611131814</code></details> | **?** | Major: 0, Minor: 0 | 2027-01-02 | ⚠️ Undetectable ARB |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2409_14.0.0.3000(EX01)<br><details><summary>MD5</summary><code>832d14fdae57427c336532de40191a30</code></details><br><details><summary>OTA Seed</summary><code>CPH2409_11.F.82_2820_202608180005</code></details> | ? | Major: 0, Minor: 120 | 2026-12-30 | ⚠️ Undetectable ARB |
| CPH2409_14.0.0.2900(EX01)<br><details><summary>MD5</summary><code>29cf8267e6a4a66a00dc480fae04cfcd</code></details> | ? | Major: 0, Minor: 120 | 2026-09-09 | ⚠️ Undetectable ARB |
| CPH2409_14.0.0.2700(EX01)<br><details><summary>MD5</summary><code>b101fe4ea22334155ed14c766bb8d1ab</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-26 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2409_14.0.0.3000(EX01)<br><details><summary>MD5</summary><code>ced5590504fe54d3672d3ba6bf061e63</code></details> | ? | Major: 0, Minor: 120 | 2026-12-13 | ⚠️ Undetectable ARB |
| CPH2409_14.0.0.2900(EX01)<br><details><summary>MD5</summary><code>5724c78163af42d048b1c4f28c4f34cd</code></details> | ? | Major: 0, Minor: 120 | 2026-10-08 | ⚠️ Undetectable ARB |
| CPH2409_14.0.0.2700(EX01)<br><details><summary>MD5</summary><code>4b628f389081f069651aaf8663ce1355</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-26 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2381_14.0.0.3000(EX01)<br><details><summary>MD5</summary><code>67130cd50f5b870b193d00bea8594851</code></details> | ? | Major: 0, Minor: 120 | 2026-09-30 | ⚠️ Undetectable ARB |
| CPH2381_14.0.0.2900(EX01)<br><details><summary>MD5</summary><code>d3d404aee89bd994b3c751eb6e416844</code></details> | ? | Major: 0, Minor: 120 | 2026-07-28 | ⚠️ Undetectable ARB |
| CPH2381_14.0.0.2700(EX01)<br><details><summary>MD5</summary><code>99fec841bb7c8abb22a11dd88b8bd73e</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-25 | ✅ Safe |

</details>


---

### OnePlus Nord N30

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| North America | CPH2513 | CPH2513_14.0.0.3220(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>21e30f2aa88d457aef59d1b30ddb8b24</code></details><br><details><summary>OTA Seed</summary><code>CPH2513_11.C.83_1830_202606111432</code></details> | **0** | Major: 0, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2513_11_C.62<br><details><summary>MD5</summary><code>0aee1de71ddf7ea9251b46d0bce01fdd</code></details><br><details><summary>OTA Seed</summary><code>CPH2513_11.C.62_1620_202501061116</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus Nord N20

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| North America | CPH2459 | CPH2459_11_C.37 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>9f446f11cb67a6b06f901f9f26f78ebe</code></details><br><details><summary>OTA Seed</summary><code>CPH2459_11.C.37_1370_202510212051</code></details> | **0** | Major: 0, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2459_11_C.24<br><details><summary>MD5</summary><code>b2dac2cc86b0f5315ce9f5ff861ac6cb</code></details><br><details><summary>OTA Seed</summary><code>CPH2459_11.C.24_1240_202410171610</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus Nord

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | AC2003 | CPH2663_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>44c5539eb7898facff28e2c39222f8cb</code></details><br><details><summary>OTA Seed</summary><code>CPH2663_11.F.18_2180_202611132025</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| India | AC2001 | CPH2661_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>5e9ad416931b2a16b0fb193a51ca2e5d</code></details><br><details><summary>OTA Seed</summary><code>CPH2661_11.F.18_2180_202611132024</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| AC2003_11_F.24<br><details><summary>MD5</summary><code>c704f8b99a545a5a53b3bbe141bfb0ec</code></details><br><details><summary>OTA Seed</summary><code>AC2003_11.F.24_2240_202510131906</code></details> | 0 | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| AC2001_11_F.24<br><details><summary>MD5</summary><code>fa6ff6d1f91c0549371c28932f7b37cc</code></details><br><details><summary>OTA Seed</summary><code>AC2001_11.F.24_2240_202510131907</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-30 | ✅ Safe |
| AC2001_11_F.23<br><details><summary>MD5</summary><code>f1ddf020e1f2fdf73dc3af5e2c80f4fb</code></details><br><details><summary>OTA Seed</summary><code>AC2001_11.F.23_2230_202312291504</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-31 | ✅ Safe |

</details>


---

### OnePlus Nord N200 5G

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| North America | DE2117 | DE2117_11_C.37 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a45075fea5890b88a4e47cb0bc73600b</code></details><br><details><summary>OTA Seed</summary><code>DE2117_11.C.37_1370_202510212052</code></details> | **0** | Major: 0, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| DE2117_11_C.34<br><details><summary>MD5</summary><code>29ba37ef58d043e6f1d6088946844fae</code></details><br><details><summary>OTA Seed</summary><code>DE2117_11.C.34_1340_202410171640</code></details> | 0 | Major: 0, Minor: 120 | 2026-12-30 | ✅ Safe |

</details>


---

### OnePlus Ace 6T

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PLR110 | PLR110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>18a70aee901acd1179ad7e9846b13f74</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.C.14_1140_202612050034</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLR110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>be313bb05f016ba67e93d0cc2e05bbb9</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.C.11_1110_202611051012</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PLR110_17.0.0.101(CN01)<br><details><summary>MD5</summary><code>a076e2d13d4c61d4390b802264b68b66</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.C.09_1090_202610072000</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-15 | ✅ Safe |
| PLR110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>2ce9f884cfc5cc27611d4d59f168b887</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.65_0650_202608071634</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PLR110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>9405af9464898ad1e50e14ab7d64baf9</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.63_0630_202607031936</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLR110_16.0.8.301(CN01)<br><details><summary>MD5</summary><code>768d172d87e65933801fd6e374aba10b</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.62_0620_202606152334</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-06 | ✅ Safe |
| PLR110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>1b9f134e55d27732141a72fe0661ec78</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.61_0610_202606060036</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-30 | ✅ Safe |
| PLR110_16.0.7.201(CN01)<br><details><summary>MD5</summary><code>cddeb10ac3142d547b1f478556e0f2e1</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.60_0600_202605181458</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-15 | ✅ Safe |
| PLR110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>e26c1c2a04e2a44a89668301a2d6cd9e</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.58_0580_202605090145</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-24 | ✅ Safe |
| PLR110_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>d51484f274245087d9eecfbbe5af7c77</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.50_0500_202603102344</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-14 | ✅ Safe |
| PLR110_16.0.3.503(CN01)<br><details><summary>MD5</summary><code>44b826a364824bfc10d0720402b8822f</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.45_0450_202601271922</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| PLR110_16.0.3.501(CN01)<br><details><summary>MD5</summary><code>adc7d4b44fd3c7dcb0bea4a13c78e098</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.43_0430_202601080207</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| PLR110_16.0.2.403(CN01)<br><details><summary>MD5</summary><code>aced29f4184f9065781679b9008375f9</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.42_0420_202512311448</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-04 | ✅ Safe |
| PLR110_16.0.2.402(CN01)<br><details><summary>MD5</summary><code>273266741cdbcad2217c4c3d256a1853</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.40_0400_202512250036</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| PLR110_16.0.1.308(CN01)<br><details><summary>MD5</summary><code>6849eca4f011cbfc58b340dff6f6a434</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.37_0370_202512170010</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PLR110_16.0.1.306(CN01)<br><details><summary>MD5</summary><code>f84d18dcf66d28b52ad061d84e6f5f06</code></details><br><details><summary>OTA Seed</summary><code>PLR110_11.A.35_0350_202511280227</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>


---

### OnePlus Ace 6

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PLQ110 | PLQ110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>eece28121d44f4d8e26db93fabd20d81</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.C.16_1160_202612051454</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLQ110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>fb2483582de5a67d44598b85adc498b4</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.C.15_1150_202611052132</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-20 | ❌ Protected |
| PLQ110_17.0.0.104(CN01)<br><details><summary>MD5</summary><code>529b2115db3b3dc306769314bf2a3115</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.C.14_1140_202610072355</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-27 | ❌ Protected |
| PLQ110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>426959f59655e11efc126bc788a9a77f</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.57_0570_202608071758</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-20 | ❌ Protected |
| PLQ110_16.0.9.402(CN01)<br><details><summary>MD5</summary><code>3172e6587add66b756130437601a35eb</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.56_0560_202607171908</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-13 | ❌ Protected |
| PLQ110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>6533ffcf2bbd162e64817a16a4156883</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.55_0550_202607092043</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| PLQ110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>9e314a544de8f6eee2a5f70ebbd07214</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.53_0530_202606051944</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| PLQ110_16.0.7.201(CN01)<br><details><summary>MD5</summary><code>d273f63966ca7af765ace3cc1c00dea2</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.52_0520_202605190531</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-15 | ❌ Protected |
| PLQ110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>391ea0e4be130f72428d2ad04a891208</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.51_0510_202605090229</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-24 | ❌ Protected |
| PLQ110_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>46eeabc74d38321151cb824c32dab035</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.42_0420_202604101212</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-14 | ❌ Protected |
| PLQ110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>4b24d6fdc2e5d35a304a5eaaaea57def</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-13 | ❌ Protected |
| PLQ110_16.0.5.700(CN01)<br><details><summary>MD5</summary><code>d8f24e1cf3c2f0ef83fe6325dca9cc12</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.39_0390_202603061256</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| PLQ110_16.0.3.502(CN01)<br><details><summary>MD5</summary><code>8a8ea78fe60581d9401cfdf93950fd8a</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.35_0350_202601050008</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-16 | ✅ Safe |
| PLQ110_16.0.2.403(CN01)<br><details><summary>MD5</summary><code>c70cfbbbd421bc0122163269b4429661</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.33_0330_202512190303</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-26 | ✅ Safe |
| PLQ110_16.0.2.402(CN01)<br><details><summary>MD5</summary><code>0b170c8300f4f7f77e52c4853bcef5bc</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.32_0320_202512040429</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| PLQ110_16.0.1.302(CN01)<br><details><summary>MD5</summary><code>22b21e9abf8974ea27e0714b21cefefc</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.30_0300_202511152342</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| PLQ110_16.0.0.207(CN01)<br><details><summary>MD5</summary><code>8204d55061bfa575e58c18a0de3622aa</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.28_0280_202511050246</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PLQ110_16.0.0.205(CN01)<br><details><summary>MD5</summary><code>071eb65c14254e8acc8fc3c6b292e315</code></details><br><details><summary>OTA Seed</summary><code>PLQ110_11.A.25_0250_202510210424</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>


---

### OnePlus Ace 5 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PKR110 | PKR110_17.0.0.102(CN01)<br><details><summary>MD5</summary><code>c66d40afc2adcbbfbe219bd066832efa</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.F.12_2120_202611301944</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PKR110_17.0.0.101(CN01)<br><details><summary>MD5</summary><code>ccd61cd0dfa5d296b914af0e16b46156</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.F.11_2110_202610310143</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKR110_17.0.0.100(CN01)<br><details><summary>MD5</summary><code>c999b6ff1e026f63fe22d5333bdd3ba0</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.F.10_2100_202610182118</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-28 | ✅ Safe |
| PKR110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>f08ebc8857b31c98d9565c3542c82b3f</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.29_1290_202608112008</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKR110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>b17e5b486bf2992bea1e37db111b4c6b</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.28_1280_202607171720</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-13 | ✅ Safe |
| PKR110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>e21af44b770bfccfa08ee63401c23b4d</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.27_1270_202607081540</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| PKR110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>2fd31a6aad09661b7f59dcc620967c21</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.26_1260_202606081952</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-16 | ✅ Safe |
| PKR110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>5962a60bd0937eae6f811d0a6e330655</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.25_1250_202605121118</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-17 | ✅ Safe |
| PKR110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>deb779d154c41264bad665cc1ce4606c</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.20_1200_202604091728</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-19 | ✅ Safe |
| PKR110_16.0.5.700(CN01)<br><details><summary>MD5</summary><code>1032105ab6780803db30bfb1ceaf8cff</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.19_1190_202603111942</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| PKR110_16.0.3.500(CN01)<br><details><summary>MD5</summary><code>a29150f57f67b99083f6a4081c468171</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.18_1180_202601100211</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PKR110_16.0.2.400(CN01)<br><details><summary>MD5</summary><code>06baa976a14a8410a779a34fe1d73224</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.17_1170_202512101224</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-04 | ✅ Safe |
| PKR110_16.0.1.300(CN01)<br><details><summary>MD5</summary><code>b8eca2908e26cf004d9a45601e97bf30</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.16_1160_202511141741</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-26 | ✅ Safe |
| PKR110_16.0.0.204(CN01)<br><details><summary>MD5</summary><code>b4585916847bf6d7076783d68bcaffe9</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.C.15_1150_202510311438</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| PKR110_15.0.0.871(CN01)<br><details><summary>MD5</summary><code>0f44432e4b1ff820e1cd2e36da6058f7</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.A.43_0430_202509191621</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-13 | ✅ Safe |
| PKR110_15.0.0.870(CN01)<br><details><summary>MD5</summary><code>1dbfdeb21b8373f6451097aafe6f6cae</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.A.42_0420_202509011332</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKR110_15.0.0.861(CN01)<br><details><summary>MD5</summary><code>daf2fd211b52eee54d34f9c8f3b818be</code></details><br><details><summary>OTA Seed</summary><code>PKR110_11.A.41_0410_202508131716</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Ace 5

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PKG110 | PKG110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>6df731c2708774e305dae73f5a58fc7b</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.H.35_3350_202612072310</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PKG110_17.0.0.105(CN01)<br><details><summary>MD5</summary><code>9dfea75816d747806f44e4cfefe708cb</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.H.31_3310_202610191910</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| PKG110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>91661e97ec24bbfa08f3198530abdb02</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.56_2560_202608111940</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-22 | ❌ Protected |
| PKG110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>6fb0095cc9c07dbdb74074c87cbb643f</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.54_2540_202607081206</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| PKG110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>a28632dc4e3e2c8b51cc6e938c87b6fb</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.53_2530_202606082356</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-06 | ❌ Protected |
| PKG110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>a2a682ea36410c580c4a6c5bd3ffcc04</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.52_2520_202605102058</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-17 | ❌ Protected |
| PKG110_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>7a161c112a315fcaf7bdb46442ad68c5</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.35_2350_202604091348</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| PKG110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>9e846bf2d37cfc10168757bbf98f9606</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.34_2340_202603192236</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-16 | ❌ Protected |
| PKG110_16.0.3.500(CN01)<br><details><summary>MD5</summary><code>d216133625b3690b7e66df13d17fc659</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.32_2320_202601090217</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-23 | ❌ Protected |
| PKG110_16.0.2.400(CN01)<br><details><summary>MD5</summary><code>687170822ca972c5575d5438c347ab1b</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.31_2310_202512101852</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-11 | ✅ Safe |
| PKG110_16.0.1.302(CN01)<br><details><summary>MD5</summary><code>26661ccd5c07e13f010623e83abfdfc5</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.F.30_2300_202511251710</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |
| PKG110_16.0.0.205(CN01)<br><details><summary>MD5</summary><code>7a84ff899a56dec114c8bf3b61016208</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.A.63_0630_202509012252</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| PKG110_15.0.0.860(CN01)<br><details><summary>MD5</summary><code>f1dc5639c3965964bdd99e4f18550857</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.A.63_0630_202509012252</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| PKG110_15.0.0.850(CN01)<br><details><summary>MD5</summary><code>674ca2648adfc246d6da3a463c85d351</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.A.62_0620_202508062102</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKG110_15.0.0.840(CN01)<br><details><summary>MD5</summary><code>76bf3492b65224f2616a016502dd00a1</code></details><br><details><summary>OTA Seed</summary><code>PKG110_11.A.60_0600_202507072320</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Ace 3 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PJX110 | PJX110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>981bc64cd529498fe5eb0f7684fc3340</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.H.11_3110_202611252004</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PJX110_16.0.5.1301(CN01)<br><details><summary>MD5</summary><code>085e8b4d31677c1f4232480631533c67</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.F.18_2180_202610152246</code></details> | 1 | Major: 3, Minor: 0 | 2026-10-26 | ❌ Protected |
| PJX110_16.0.5.1001(CN01)<br><details><summary>MD5</summary><code>12acd5d1b01dc3a03fec06a9a4f1a9c3</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.F.17_2170_202607201354</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| PJX110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>7730a2a0baf2376a6bb857d9e9767c93</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.F.16_2160_202604131742</code></details> | 1 | Major: 3, Minor: 0 | 2026-08-06 | ❌ Protected |
| PJX110_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>171c22c558cc25e3624419a11a80a420</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.F.12_2120_202511161234</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PJX110_15.0.0.861(CN01)<br><details><summary>MD5</summary><code>8b9af5316e75bf1a3332a3dae65deacf</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.C.39_1390_202510112122</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| PJX110_15.0.0.500(CN01)<br><details><summary>MD5</summary><code>9d263a30644f553dcd0958a84c3894c3</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.C.21_1210_202501102256</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-06 | ✅ Safe |
| PJX110_14.1.0.510(CN01)<br><details><summary>MD5</summary><code>8cd9735ba7301c2b9311f0a1aae46b75</code></details><br><details><summary>OTA Seed</summary><code>PJX110_11.A.41_0410_202410221156</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |

</details>


---

### OnePlus Ace 3V

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PJF110 | PJF110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>aaab87845db757fe0b4c2cc7fd72cd73</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.H.08_3080_202611252044</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PJF110_16.0.5.1301(CN01)<br><details><summary>MD5</summary><code>ed5ace3cdc7b71351599c542ce077099</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.F.16_2160_202610141722</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PJF110_16.0.5.1001(CN01)<br><details><summary>MD5</summary><code>0539d2c86f1cdf01ed5c0d63d5f30498</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.F.15_2150_202607271340</code></details> | 0 | Major: 3, Minor: 0 | 2026-08-14 | ✅ Safe |
| PJF110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>da7644a47989fb00e21c13015af886a8</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.F.14_2140_202604141734</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PJF110_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>856a520469ed78dce30155893f413617</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.F.10_2100_202511171630</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-22 | ✅ Safe |
| PJF110_15.0.0.500(CN01)<br><details><summary>MD5</summary><code>99f6ed36e6b64144836d9cf1531c96f7</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.C.26_1260_202501102056</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| PJF110_14.0.1.720(CN01)<br><details><summary>MD5</summary><code>a1331494ba071363e8b2fba9138258e1</code></details><br><details><summary>OTA Seed</summary><code>PJF110_11.A.47_0470_202410131502</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>


---

### OnePlus Ace 3

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PJE110 | PJE110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>79b6018bda18016377577a6af4269785</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.H.21_3210_202611231131</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PJE110_16.0.5.1301(CN01)<br><details><summary>MD5</summary><code>e24f761bbadffeab86ecf56ce42b1434</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.F.32_2320_202610191534</code></details> | 0 | Major: 2, Minor: 0 | 2026-12-30 | ✅ Safe |
| PJE110_16.0.5.1002(CN01)<br><details><summary>MD5</summary><code>fd1b0301a17e416e4eab063ec082ac68</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.F.31_2310_202607172126</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-31 | ✅ Safe |
| PJE110_16.0.5.701(CN01)<br><details><summary>MD5</summary><code>20e0b3d0af30642118e358cb3cbf6bc8</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.F.29_2290_202604091628</code></details> | 0 | Major: 2, Minor: 0 | 2026-11-08 | ✅ Safe |
| PJE110_16.0.1.300(CN01)<br><details><summary>MD5</summary><code>2133450d657b8accda00dcd97101de80</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.F.25_2250_202511171936</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-22 | ✅ Safe |
| PJE110_15.0.0.870(CN01)<br><details><summary>MD5</summary><code>41ecfd297b1aa4b2d71410e4dd817781</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.C.48_1480_202509281306</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-20 | ✅ Safe |
| PJE110_15.0.0.600(CN01)<br><details><summary>MD5</summary><code>aa6baa53941cb20c2cb430343c16bdba</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.C.33_1330_202502131954</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-18 | ✅ Safe |
| PJE110_14.0.0.817(CN01)<br><details><summary>MD5</summary><code>e0487fc4818e8a2837aaf5f01dfae06e</code></details><br><details><summary>OTA Seed</summary><code>PJE110_11.A.78_0780_202411072112</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-26 | ✅ Safe |

</details>


---

### OnePlus Turbo 6

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PLU110 | PLU110_17.0.0.110(CN01)<br><details><summary>MD5</summary><code>206e34b94358c22394d40a9147cc16d7</code></details><br><details><summary>OTA Seed</summary><code>PLU110_11.C.19_1190_202612121630</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLU110_17.0.0.100(CN01)<br><details><summary>MD5</summary><code>b6ca8d25bd2317ab8e4ddd64f6825c23</code></details><br><details><summary>OTA Seed</summary><code>PLU110_11.C.13_1130_202611111814</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| PLU110_16.0.10.600(CN01)<br><details><summary>MD5</summary><code>8067ee9258680e3b1ddafc9446cfe34e</code></details><br><details><summary>OTA Seed</summary><code>PLU110_11.A.55_0550_202609111240</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLU110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>e8f027598ac300ac6a564a02d5e29c7d</code></details><br><details><summary>OTA Seed</summary><code>PLU110_11.A.54_0540_202607092322</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLU110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>23f65cfcf25515611d4aa9e35a8ce997</code></details><br><details><summary>OTA Seed</summary><code>PLU110_11.A.52_0520_202606051950</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLU110_16.0.7.201(CN01)<br><details><summary>MD5</summary><code>567def86c23d9de62cf83b016cb32aea</code></details><br><details><summary>OTA Seed</summary><code>PLU110_11.A.51_0510_202605181644</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLU110_16.0.7.200(CN01)<br><details><summary>OTA Seed</summary><code>PLU110_11.A.50_0500_202605090205</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLU110_16.0.2.407(CN01)<br><details><summary>OTA Seed</summary><code>PLU110_11.A.27_0270_202601050004</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Turbo 6V

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PLY110 | PLY110_17.0.0.102(CN01)<br><details><summary>MD5</summary><code>d732317e8185061ae455f8c96af26eb9</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLY110_17.0.0.101(CN01)<br><details><summary>MD5</summary><code>193a66505fa12bbd7ae2562afcf62fdc</code></details><br><details><summary>OTA Seed</summary><code>PLY110_11.C.11_1110_202611041133</code></details> | 1 | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| PLY110_16.0.10.600(CN01)<br><details><summary>MD5</summary><code>845125087b6a56b9784a8a6b6c891b54</code></details><br><details><summary>OTA Seed</summary><code>PLY110_11.A.45_0450_202609082024</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| PLY110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>da284303471f4f79303431c50a7f81b1</code></details><br><details><summary>OTA Seed</summary><code>PLY110_11.A.39_0390_202607101221</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| PLY110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>0d93b028999bae8db9b8137a57e8c440</code></details><br><details><summary>OTA Seed</summary><code>PLY110_11.A.37_0370_202606032110</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| PLY110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>453b34114053222f70588165bd080a64</code></details><br><details><summary>OTA Seed</summary><code>PLY110_11.A.36_0360_202605070113</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |
| PLY110_16.0.2.412(CN01)<br><details><summary>OTA Seed</summary><code>PLY110_11.A.22_0220_202601052046</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Pad 4

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | OPD2514 | OPD2514_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7f7c57230b3c285012e08dd5e408d7a5</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.C.09_1090_202611202013</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | OPD2514 | OPD2514_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>6d84e0cc639cbcd45cc78699bd9297d9</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.C.09_1090_202611202012</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2514_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>1a42931d3d061e229da1fff1cbd04fe6</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.C.08_1080_202610220019</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2514_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>56fac9cb6aadebfb4104a7b2e7df6bcb</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.A.38_0380_202608042337</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2514_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>84c801158a97be16fb32c5505e1374f5</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.A.32_0320_202606302053</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2514_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>b8340433b7186e3341183e8e9d04b8d6</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.C.08_1080_202610220018</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2514_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>33a14d05e026fbf93410f1cf658944d6</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.A.38_0380_202608042336</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2514_16.0.9.401(EX01)<br><details><summary>MD5</summary><code>f031de745c54d192a42b91a4141d209f</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.A.32_0320_202606302052</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2514_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>82ffdfeec01164192d5c294588889f03</code></details><br><details><summary>OTA Seed</summary><code>OPD2514_11.A.30_0300_202605281603</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2514_16.0.7.220(EX01)<br><details><summary>OTA Seed</summary><code>OPD2514_11.A.28_0280_202605151142</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Pad 3 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | OPD2513 | OPD2513_17.0.2.300(CN01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b94ffb743249c2922e29f79cc405a306</code></details><br><details><summary>OTA Seed</summary><code>OPD2513_11.C.18_1180_202612051604</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2513_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>9b57386e6d1d092f32245c9082bf5627</code></details><br><details><summary>OTA Seed</summary><code>OPD2513_11.C.17_1170_202611051230</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2513_17.0.0.105(CN01)<br><details><summary>MD5</summary><code>4fb23787f5d9141d21c95a1f0e327c5a</code></details><br><details><summary>OTA Seed</summary><code>OPD2513_11.C.16_1160_202610062130</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2513_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>4617f09f6bba39b5e0ced0d5e029a56c</code></details><br><details><summary>OTA Seed</summary><code>OPD2513_11.A.36_0360_202608071148</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| OPD2513_16.0.9.402(CN01)<br><details><summary>MD5</summary><code>f9530c5d529db1b467ac20fd1011e82c</code></details><br><details><summary>OTA Seed</summary><code>OPD2513_11.A.33_0330_202607070032</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### OnePlus Pad 3

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | OPD2415 | OPD2415_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>fee5572000845fdebcedc6b6f3c393fb</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.F.38_2380_202612092339</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| Europe | OPD2415 | OPD2415_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>a78491e4744218444c629fedeb07fb1f</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.F.38_2380_202612092339</code></details> | **1** | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| India | OPD2415 | OPD2415_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>47dfeb70c5a146b08a3869b268cf464a</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.F.39_2390_202612241922</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| North America | OPD2415 | OPD2415_16.0.10.600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>994f7ce06597aad6910d41794abda1a1</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.28_1280_202609120013</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2415_17.0.0.103(EX01)<br><details><summary>MD5</summary><code>66e5d6c21f45c5db17b8bb81d4e6c799</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.F.33_2330_202611050110</code></details> | 1 | Major: 3, Minor: 0 | 2027-01-01 | ❌ Protected |
| OPD2415_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>15ec42387ec4224a61abe2af8cf832fb</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.28_1280_202609120012</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-25 | ❌ Protected |
| OPD2415_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>b902215b77048e5d2f28d8166a4f7257</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.27_1270_202607101144</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-28 | ❌ Protected |
| OPD2415_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>b51854906b227c5ce7cda13d52cdbda4</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.26_1260_202605071540</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-24 | ❌ Protected |
| OPD2415_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>c245716d418c3a6417df4662dfae9efb</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.23_1230_202603191949</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| OPD2415_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>64101499d86baf3ef11eb91384f782fe</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-26 | ❌ Protected |
| OPD2415_16.0.1.302(EX01)<br><details><summary>MD5</summary><code>29a03855c25e72197c24d5c603ace45a</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.20_1200_202512011521</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| OPD2415_16.0.0.211(EX01)<br><details><summary>MD5</summary><code>6be9e071c6c3284866ddd02c06e52fb0</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.16_1160_202510310220</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2415_17.0.0.103(EX01)<br><details><summary>MD5</summary><code>fde88e17629a02718ad9933503ee8c23</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.F.33_2330_202611050110</code></details> | 1 | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| OPD2415_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>b4c760ac5af28253d8bf5e46eee61ae7</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.28_1280_202609120012</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-25 | ❌ Protected |
| OPD2415_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>ff553091027315b3409c3e434cfad4bd</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.27_1270_202607101144</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2415_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>6cb0ddd39d3488f1cb35f0cda85bfdbf</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.26_1260_202605071540</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2415_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>efad8cb2b8e9024919366bd0699c934f</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.23_1230_202603191949</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-25 | ❌ Protected |
| OPD2415_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>2a9096260fd856ede66700ddf207b49b</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-26 | ❌ Protected |
| OPD2415_16.0.1.302(EX01)<br><details><summary>MD5</summary><code>9dbeb1decd4e820a95dd6c8ecf68b87e</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.20_1200_202512011521</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-10 | ✅ Safe |
| OPD2415_16.0.0.211(EX01)<br><details><summary>MD5</summary><code>6070fbd5daf4d3ea7ae7e5e5af4d67cc</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.16_1160_202510310220</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2415_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>dcd71ffce0f9a8b5269e7a760c1fcab3</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-16 | ❌ Protected |
| OPD2415_17.0.0.103(EX01)<br><details><summary>MD5</summary><code>62990b12041be63144727539fe86b94e</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.33_2330_202611050109</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-30 | ❌ Protected |
| OPD2415_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>c57b6e0e0476998f4f35775297c48bb4</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.28_1280_202609120013</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| OPD2415_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>de27a12f3d0894175dbe17a417c292ad</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.27_1270_202607101143</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| OPD2415_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>c57a11ff5570b3f26687d9babc3193b7</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.26_1260_202605071542</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2415_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>8f4c4c2d5cc38455bf74e3f20c0884b2</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-18 | ❌ Protected |
| OPD2415_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>f04541e8fba46fe4b066b7f7deaa0334</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.22_1220_202601222325</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2415_16.0.1.302(EX01)<br><details><summary>MD5</summary><code>ed72adfd06e1f9684e051be6fc797d02</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.20_1200_202512011522</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |
| OPD2415_16.0.0.211(EX01)<br><details><summary>MD5</summary><code>31422d40cca779e619e20aec05910e61</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.16_1160_202510310219</code></details> | 0 | Major: 3, Minor: 0 | 2026-04-20 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2415_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>bcbfbef48945cdf2037e45639deba973</code></details><br><details><summary>OTA Seed</summary><code>OPD2415_11.C.27_1270_202607101143</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-30 | ❌ Protected |
| OPD2415_15.0.1.500(EX01)<br><details><summary>MD5</summary><code>4a431268abcc614778a06fa408aa1064</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-27 | ✅ Safe |

</details>


---

### OnePlus Pad 2 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | OPD2413 | OPD2413_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>d1c2ed230a16111e29a806d722ec370e</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.F.38_2380_202612062325</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2413_17.0.0.103(CN01)<br><details><summary>MD5</summary><code>e08a8f50a437f32f57a027c8d87969d3</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.F.33_2330_202611050127</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-13 | ❌ Protected |
| OPD2413_16.0.10.600(CN01)<br><details><summary>MD5</summary><code>aef84a65577444a3a7d2bbae6c068b3a</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.35_1350_202609120016</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-30 | ❌ Protected |
| OPD2413_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>c7d36364f94daa509c19f71b1e100982</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.34_1340_202607031844</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2413_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>2681c6c59925c4cf41efeb658f765afe</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.33_1330_202606041639</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-13 | ❌ Protected |
| OPD2413_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>f6a77eeb8ff0270c4f557d84999d4891</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.32_1320_202604291823</code></details> | 1 | Major: 3, Minor: 0 | 2026-06-15 | ❌ Protected |
| OPD2413_16.0.3.501(CN01)<br><details><summary>MD5</summary><code>7af2eda10018ec1b4c0d66b1df258e55</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.23_1230_202601200148</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-22 | ✅ Safe |
| OPD2413_16.0.2.400(CN01)<br><details><summary>MD5</summary><code>d91040afb739f2b5b119cc9cc585a7c9</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.20_1200_202512101921</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| OPD2413_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>a29d0fc70c772358d489097213b8e2ad</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.C.19_1190_202511222331</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-26 | ✅ Safe |
| OPD2413_15.0.1.801(CN01)<br><details><summary>MD5</summary><code>92b47da43846054c6906e8d5fb78c1a2</code></details><br><details><summary>OTA Seed</summary><code>OPD2413_11.A.37_0370_202509231754</code></details> | 0 | Major: 3, Minor: 0 | 2026-02-25 | ✅ Safe |

</details>


---

### OnePlus Pad 2

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Global | OPD2403 | OPD2403_17.0.0.101(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7ab85cf6a02cccdf37901bb244a1d04d</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.H.10_3100_202611231802</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| Europe | OPD2403 | OPD2403_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>96e8ee88ae3befac4251996d8cf7fa67</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.H.10_3100_202611231802</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| India | OPD2403 | OPD2403_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>127695bcd96d7a30783a4f3dfac4ef98</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.H.10_3100_202611231801</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |
| North America | OPD2403 | OPD2403_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b68bfee3ddfaec6473e60f3a21ac105a</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.33_2330_202611102229</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>Global History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2403_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>f7d10f5a3f0de4e509f8d8b369bdd79a</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-26 | ❌ Protected |
| OPD2403_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>5ac05b3d73acbda3b6b108a888856238</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-25 | ❌ Protected |
| OPD2403_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>21569a230e8d2ba0e284cfd09b38bd4e</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-29 | ❌ Protected |
| OPD2403_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>781a23dab883a68036e86367a2bee006</code></details> | 1 | Major: 3, Minor: 0 | 2026-07-27 | ❌ Protected |
| OPD2403_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>a2af0d57211c379b8bf70f5a0bd381a5</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-22 | ❌ Protected |
| OPD2403_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>dcf3998f433db53966a08aa889ce5228</code></details> | 1 | Major: 3, Minor: 0 | 2026-03-26 | ❌ Protected |

</details>

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2403_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>f5d02ceab982344a728b201550566d9a</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.33_2330_202611102228</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-26 | ❌ Protected |
| OPD2403_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>6eadbcf8d1c9f3fc33c2c61edcf7ebaa</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.32_2320_202609102305</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2403_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>0a1df6596f371b7bbd675e7496058880</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.31_2310_202607201820</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-09 | ❌ Protected |
| OPD2403_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>932d5fd69517e240ac78d907cb851051</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.29_2290_202605081201</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2403_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>995d3095adbd8be28edf59e85c3d29e0</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-20 | ❌ Protected |
| OPD2403_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>8440c19505c47de99a60f66a9daa8d17</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.27_2270_202601201221</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| OPD2403_16.0.0.202(EX01)<br><details><summary>MD5</summary><code>8e31a7ea8e1c47112de078f2e8b5644c</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.21_2210_202510311238</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2403_16.0.5.1302(EX01)<br><details><summary>MD5</summary><code>7d01c195e08f4650ce0c635a39978d97</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.33_2330_202611102229</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-25 | ❌ Protected |
| OPD2403_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>7a4fa50bc05cab42eb3a252a173fc263</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.32_2320_202609102304</code></details> | 1 | Major: 3, Minor: 0 | 2026-09-22 | ❌ Protected |
| OPD2403_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>e24794214f2487fd0b792ac5fae98825</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.31_2310_202607201811</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| OPD2403_16.0.5.702(EX01)<br><details><summary>MD5</summary><code>2656de07da8debe1664be8d63cca8492</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.29_2290_202605081200</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-08 | ❌ Protected |
| OPD2403_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>81159aae331be32f00155760c8b14b14</code></details> | 1 | Major: 3, Minor: 0 | 2026-05-19 | ❌ Protected |
| OPD2403_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>b549aa2ee70831834ff52baada2f91f0</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.27_2270_202601201220</code></details> | 1 | Major: 3, Minor: 0 | 2026-04-20 | ❌ Protected |
| OPD2403_16.0.1.301(EX01)<br><details><summary>MD5</summary><code>b45470fbeb6a785f32209d7711e37ffa</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.25_2250_202512102154</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| OPD2403_16.0.0.202(EX01)<br><details><summary>MD5</summary><code>d3dd8401e908aa37be0d34921c04068e</code></details><br><details><summary>OTA Seed</summary><code>OPD2403_11.F.21_2210_202510311239</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |

</details>

<details>
<summary>📜 <b>North America History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2403_16.0.5.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7960b7ad33e046dab083d252971fec40</code></details> | 1 | Major: 3, Minor: 0 | 2026-11-09 | ❌ Protected |

</details>


---

### OnePlus Pad Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | OPD2404 | OPD2404_17.0.0.101(CN01)<br><details><summary>MD5</summary><code>168a20aea0a1ad09d5248e59241396f4</code></details><br><details><summary>OTA Seed</summary><code>OPD2404_11.H.10_3100_202611231838</code></details> | **1** | Major: 3, Minor: 0 | 2027-01-02 | ❌ Protected |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| OPD2404_16.0.5.1201(CN01)<br><details><summary>MD5</summary><code>a9f6605437808910dbd2b5119e664f0d</code></details><br><details><summary>OTA Seed</summary><code>OPD2404_11.F.30_2300_202608140040</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-31 | ❌ Protected |
| OPD2404_16.0.5.702(CN01)<br><details><summary>MD5</summary><code>8fd88112ddef5b87ccc4b1d46cf4823e</code></details><br><details><summary>OTA Seed</summary><code>OPD2404_11.F.29_2290_202605081156</code></details> | 1 | Major: 3, Minor: 0 | 2026-12-29 | ❌ Protected |

</details>


---

### Oppo Reno16

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>8e030a59393a54ffcbbe8b640105f788</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062155</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| India | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>90f29d8cf2dbf4547b910a692262e81c</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Singapore | CPH2865 | CPH2865_16.0.10.601(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>4aa3c9eccf13d46d43a5721ca4780c16</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Taiwan | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3b4ffcdd7f8cb148c8dc7085e388172a</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Malaysia | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>32b1b5426465ad6e4f06c60614637b32</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Indonesia | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>abc34715b2c1a026df43808cfbd2974c</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Thailand | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>69cd0d5617250ecf96311a52f5b5bad3</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Vietnam | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7cf9ffa723b54c6cf561ba408cf71c47</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Japan | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7353f4956816eebbc2cc1d4b13e995ea</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Egypt | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>05fdc4f65eecb38e304e6e2a5ce0328a</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Saudi Arabia | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3a5e3c391c13f8f801151cdfdd5c3691</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Mexico | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>2844983d9ab7d2f32141e2c59bbeb536</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Turkey | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7046e58ac79e6810855cc92b78542726</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120653</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Philippines | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>cdb0e5e67fd590f7540af27bac3a3f63</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Sri Lanka | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>43434016d34cc38cdd271eaf44162a52</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Brazil | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>0f80f0e8cd36aa9cf9d26e849b6df029</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Middle East | CPH2865 | CPH2865_17.0.1.200(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b8bbe2bc89f87a8a70cf7bc1c921b33a</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Russia | CPH2865 | CPH2865_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>86e1d431c42bdd2b656570fe8cc056c5</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.28_1280_202612120652</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>59d2347a595955a140b4fe0e4065eb3f</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082024</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>99c79604012c783e65d4b92e74164c56</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110101</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.8.301(EX01)<br><details><summary>MD5</summary><code>6e441c116682f23b33b17c380cb0ce99</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.33_0330_202606172123</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>bc633a901da4d9e8aa7edb23bda83221</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2865_17.0.1.101(EX01)<br><details><summary>MD5</summary><code>4aa1452dd09e9ff1b3af053604721b15</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.25_1250_202611010030</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>f928ea1904f88e00a65b6b0e5644e42c</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>a788bf1edc347769b329f7459ae04252</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>829bc97c79afedeeb8584f69d832db3b</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.36_0360_202607080013</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>819e935ffd51fec7f6ccbd19756007d5</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2865_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>f77450dc1e19f7772f28430784865416</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.36_0360_202607080013</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Taiwan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>85e24798fc0f98e8865afb5e4c5a4007</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>7438f9a530d7120b36a0acfcd7255efe</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>7eff3c2656e1e91b76a078b7a626d86c</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.36_0360_202607080013</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Malaysia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>5ce671f3dfa956b0291f76bc0dd48e42</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>35166b522af2e29d2817121e790a1902</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>96bd287c5dff592fd26c4a18e220e4d5</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Indonesia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>4b9dad7782939e98d457a397a4f108f9</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>d7ea87cbe0d58cfaa3072672df3effca</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>82164193324375304a4fa3b23ec02d20</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Thailand History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>98b7b2c7ebc699931a237f6e46323229</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.27_1270_202611172052</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| CPH2865_16.0.10.602(EX01)<br><details><summary>MD5</summary><code>2a6b1255c4fb139a8dd66f0d275892f9</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.43_0430_202609162209</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>de704876406221430c21e0e60a4bdd71</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>f557e13375736be38053742214aa569f</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Vietnam History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2865_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>0c665a7de4b69d6cdb986b5d641f9822</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.C.26_1260_202611062154</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| CPH2865_16.0.10.601(EX01)<br><details><summary>MD5</summary><code>e588d32637463be91dc543c74be93a2e</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.42_0420_202609082022</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2865_16.0.10.501(EX01)<br><details><summary>MD5</summary><code>0300cf3be4a663f7e0d679a090884276</code></details><br><details><summary>OTA Seed</summary><code>CPH2865_11.A.39_0390_202608110100</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>


---

### Oppo Reno10 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| India | CPH2525IN | CPH2525_13.1.1.147(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>abb2a1ef3450621de3073f48d5215b19</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.A.07_0070_202308041705</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Singapore | CPH2525SG | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b574e2fb8c6b534511286a72a8bb9040</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Taiwan | CPH2525TW | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>ad73b8f3c2a149a4bdca9cfcf2e8cc34</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Malaysia | CPH2525MY | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>4a13d9a72450ac360cb49506a3471907</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Indonesia | CPH2525ID | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>d4b9b7f44299b946ed4fc311351ec70a</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Thailand | CPH2525TH | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>347b892e993cf781287c4f3163d64edb</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Vietnam | CPH2525VN | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7bbfceebe4026547189dfbb0294e9eb3</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Asia Pacific | CPH2525 | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>562afe2cdfa095f89e203564fc659fbb</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Oceania | CPH2525OCA | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>784df19225a168a7df9c393b6c02abbf</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Saudi Arabia | CPH2525SA | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>9f0a4ea6b5563be7741524dde1c5b729</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Philippines | CPH2525PH | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b63a7f55f39ea351c36a8bdca9432f66</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Middle East | CPH2525MEA | CPH2525_15.0.0.1910(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>1598a17dcc9df66ab0d586af0e010aac</code></details><br><details><summary>OTA Seed</summary><code>CPH2525_11.F.72_2720_202607311259</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>2f80a6de553f06c5b659806d5fc6b6b9</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>59849b739cec623c99e32d1441b2a12b</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-01 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>308573b1553dc7381448f4a4a669b42c</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-28 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>3835050ceee6140cf06affe9cf7db263</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-27 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Taiwan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>51f6e934a1f55bd32fe46026895d55ab</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>b7d91594cd038c0d69b8e9d3f35a7eec</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-07 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>2c5dbdc609f8eec4e127584dc103c82f</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-25 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>d3aeff26f756d3b5e7e85de67999662c</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Malaysia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>d5cb83b71e9664fdec59fa344264512e</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>274a18d9559be7d7c94435c35a8e79ae</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-01 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>6966558af815390daee7bcaca2a5885f</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-25 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>0da7796177735bd736ae027aad6ffbde</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Indonesia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>6a24db8efd1483da235f2d1d46ba9eca</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>08dedbe5d8ae672e5aad56f3a8d8a362</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-07 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>afbfa780bdb0d4eb6b31ad63bf895804</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-25 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>b502f539b8bc91a414018a5eebd68250</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Thailand History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>ba30a505d308a1414f06b4cf23ab0871</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>6a25d7a1080dd636ca9eb74608fe2681</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-07 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>19f4a1e35ab303463061db6c4d91ff1e</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-25 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>b72448e68f81b4efb446f67570935915</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Vietnam History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>bee60bfdea5941ebd6b74b64d2ee5666</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>ac9434c69d38425fbd3e0b31beef122f</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-01 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>f072fc3b8c605d96852168abe549d873</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-22 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>945e55b6759b3147e2661e0db1cdb0a3</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-27 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Asia Pacific History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>92e65d7b95d5f6e1a28125938b158e59</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>0bc28c21ad6cfe29583670eaf46ff7ca</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-15 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>dbd2b3559dd8b1ef6c62d26ff1df4dcb</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-28 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>7ffcae1c7860325a9db9ebd846c9f072</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-27 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Oceania History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>0407edf6593a82dc2d02b13bc38c0a2e</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>6554872f0d665c9a77cefb972287a7e5</code></details> | 0 | Major: 0, Minor: 120 | 2026-04-01 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Saudi Arabia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>6260acd0c725d9b5d2c66c9ebebe1c55</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>0337b5c9112b7f4862df3e384b133654</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-07 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>1f6d57b4a491cfdc11ea8a67d480eebc</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-28 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>c1f95a3c9caae0d0a89c62e9d6589fea</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Philippines History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>9fdc262d0e71288ea7ac1d1aefb40125</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>0ebdf90eae9d86caa8d112ba68565ed1</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-01 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>8b682eb6bda3ae1adb3a75bbe4cea3ee</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-25 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>1f6e08b4926652d580b2fce0839b95f4</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Middle East History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2525_15.0.0.1901(EX01)<br><details><summary>MD5</summary><code>666e479b07fe7e4443e58a5c1e61b1e5</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-28 | ✅ Safe |
| CPH2525_15.0.0.1801(EX01)<br><details><summary>MD5</summary><code>d6c541a6a7cbc905257da9f2c89370bf</code></details> | 0 | Major: 0, Minor: 120 | 2026-07-15 | ✅ Safe |
| CPH2525_15.0.0.1603(EX01)<br><details><summary>MD5</summary><code>ae1e910b70f736368c2aec048b8f1d99</code></details> | 0 | Major: 0, Minor: 120 | 2026-05-28 | ✅ Safe |
| CPH2525_15.0.0.1600(EX01)<br><details><summary>MD5</summary><code>d75e6df459ee8ed050e99e143a9ffe1c</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-27 | ✅ Safe |

</details>


---

### Oppo Find X9 Ultra

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>53860ca3239b4198f4e9012cdbf2db2f</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060039</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| India | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>71091514ff812f47fb8c47d3fb320a25</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Singapore | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>8f6b5abf2abd036e1b13238616d9f7f5</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| Taiwan | CPH2841 | CPH2841_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>461151bdb4f38d7a7a589fd05beff99b</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.12_1120_202611051008</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Malaysia | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>c8abab2ea4d09a97aa32f33f080c2ee0</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Indonesia | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>13382c9dd7a76300fd129d6251429ccf</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Thailand | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>46a0518357ebb41b617d087a572cc904</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Vietnam | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>83d3fc461cc3b51fc0673fe178b61669</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-30 | ✅ Safe |
| Japan | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>3aabec5f833901def79c6395930c72cd</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| Asia Pacific | CPH2841 | CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>46984d809bb946e82b800a087f339151</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Mexico | CPH2841 | CPH2841_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>6be4426bbe82ac4972e0f5229d554948</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.14_1140_202612060038</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| China | PMA110 | PMA110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>65fae734e6bb245c196b2a9aa84da43f</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.23_1230_202612022314</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>890f941980a597ecc451a794fbaac331</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.12_1120_202611051006</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>d33103a5f652448953cf891bd6a54e26</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.10_1100_202610181149</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>ef5a83b99984f69d193c1400e711779b</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311129</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>9002847b43b65086e555ad6864d8ccd2</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061821</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2841_16.0.8.304(EX01)<br><details><summary>MD5</summary><code>4ab505298c42908ab8c9c5d91aeb3635</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.53_0530_202606031013</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>India History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>28deb46ee4a6595437e48fc86c5e796c</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.12_1120_202611051008</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>d874504e16fd15001706adbf698d6074</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>3e164645de5ff6aa635ff9060cc8215d</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>bbe7f6b84f3ab8372bc6491929174a76</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>a6f4522ea19b3277f34d848d0c98574f</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>226637711504856c0a4ffe167a30afb1</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>966b8594d1596809cced4ff1736a77d7</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Taiwan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>6363d007487cd3cedf95510a85780fc1</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>5eb9b43a2b9a723df2ab720493ef72ee</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>6419b5d734663320b1682d52b375781b</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Malaysia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>ffdba23f1f73cb22118b8c217ead1b86</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.12_1120_202611051008</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>887a88e018a55e1e4a03b5744f6500dd</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>a6a7e553e8926beac0d93d7bf60070f4</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>ca649e34a6cb0ea300a933df2e98b165</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Indonesia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>28f332f7571ec71befaec56a00e12dde</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.12_1120_202611051008</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>204fd2644a48c9ae9d9fbacf22c1ba1b</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>724f763b57631c6f6cb91c2fd499e440</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>6245f37cf1427f0fbbf6e4b6ec1ab6f0</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Thailand History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>022f3b8151f665c0a99b13a59a277dc8</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>025801b2ab0985cccec01b04704cfc47</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>01a7ee7660a2504df3482899d9deed46</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Vietnam History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>f6981f731863229dc20c4cc844566274</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>c775c579e4990e79f923cf2a9bf539ce</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>bd828b126acd2f69fcec1c95d08b2a06</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Japan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>584a184dd56f19c6ae8c53fc2dbbce73</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.10_1100_202610181148</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>feed4a742ac84167f4102731c8e00d53</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>8d249e4c62e18550b9f36417c2cad567</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Asia Pacific History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>01cb7a5d8728b649a6bb01d687b98209</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Mexico History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2841_17.0.1.200(EX01)<br><details><summary>MD5</summary><code>e49552693f2d848a45e780d2842d77cf</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.C.12_1120_202611051008</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>ccb0f0db54dc2792d755c1f03938bff7</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.63_0630_202607311128</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| CPH2841_16.0.9.403(EX01)<br><details><summary>MD5</summary><code>0e54fbe3f72a168fcdae0c02f278d30d</code></details><br><details><summary>OTA Seed</summary><code>CPH2841_11.A.61_0610_202607061820</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PMA110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>65fae734e6bb245c196b2a9aa84da43f</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.23_1230_202612022314</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA110_17.0.0.106(CN01)<br><details><summary>MD5</summary><code>253c41ac4d02bdebc3d1270c2b2a2667</code></details><br><details><summary>OTA Seed</summary><code>PMA120_11.C.21_1210_202611040031</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA110_17.0.0.105(CN01)<br><details><summary>MD5</summary><code>29ccb3c9ecd759718c6b59080647586f</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.21_1210_202611040030</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA110_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>354435acdb140b6026aa4ce5e1acdbf0</code></details><br><details><summary>OTA Seed</summary><code>PMA120_11.C.20_1200_202610051631</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA110_16.0.9.402(CN01)<br><details><summary>MD5</summary><code>60f8c081f27fa6095879cfff90e7dbcf</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.20_1200_202610051630</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### Oppo Find X9 Ultra Satellite

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PMA120 | PMA120_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>452697bd3790ed070127fcf73afb1c45</code></details><br><details><summary>OTA Seed</summary><code>PMA120_11.C.23_1230_202612022315</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PMA120_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>65fae734e6bb245c196b2a9aa84da43f</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.23_1230_202612022314</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA120_17.0.0.106(CN01)<br><details><summary>MD5</summary><code>354435acdb140b6026aa4ce5e1acdbf0</code></details><br><details><summary>OTA Seed</summary><code>PMA120_11.C.20_1200_202610051631</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PMA120_17.0.0.105(CN01)<br><details><summary>MD5</summary><code>29ccb3c9ecd759718c6b59080647586f</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.21_1210_202611040030</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA120_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>354435acdb140b6026aa4ce5e1acdbf0</code></details><br><details><summary>OTA Seed</summary><code>PMA120_11.C.20_1200_202610051631</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PMA120_16.0.9.402(CN01)<br><details><summary>MD5</summary><code>60f8c081f27fa6095879cfff90e7dbcf</code></details><br><details><summary>OTA Seed</summary><code>PMA110_11.C.20_1200_202610051630</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>


---

### Oppo Find X8 Ultra

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| China | PKJ110 | PKJ110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>9996f0675e9ab71230ddad86e29ce9a4</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.F.31_2310_202612080032</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PKJ110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>9996f0675e9ab71230ddad86e29ce9a4</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.F.31_2310_202612080032</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKU110_17.0.1.201(CN01)<br><details><summary>MD5</summary><code>3b131c9fe5efca5cfdb65e318ae48538</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.F.30_2300_202611110049</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKJ110_17.0.1.201(CN01)<br><details><summary>MD5</summary><code>5cb68a05e451b3a4b3d7f537b2ad97d0</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.F.30_2300_202611110048</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKU110_17.0.0.104(CN01)<br><details><summary>MD5</summary><code>1c2187afca7c8df58488aacffe8c6ee4</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.F.27_2270_202610072351</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_17.0.0.104(CN01)<br><details><summary>MD5</summary><code>6a420e780a6c7c3630da0b26c0dc5f37</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.F.27_2270_202610072350</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>091269146c51db71da082907c39813ef</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.73_1730_202608011513</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>bf9eea5ec1c3bf78918d79dbc2735398</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.73_1730_202608011512</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKU110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>0e9d216b4634a117eec5f0e66d889fef</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.72_1720_202607071034</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.9.401(CN01)<br><details><summary>MD5</summary><code>313ec4efe613405542a0f7ea407bd7c5</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.72_1720_202607071040</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PKU110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>a03c8ef2d0f66b86674a0761d754da8b</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.71_1710_202607020043</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>49fc2db33b7d23f3ee367df05a079861</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.71_1710_202607020042</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>5d178867bdd6a4d9a246ea5cf5ce810e</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.70_1700_202605302245</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>7af0adb613466cb777a96c311e63f9c3</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.70_1700_202605302244</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>882cdfa7d2d11d93ca1490f4534cef3e</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.69_1690_202604291746</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>2dfbaceba35ba1579c0e2abbc2529d19</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.69_1690_202604291747</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.3.500(CN01)<br><details><summary>MD5</summary><code>6a3d1e81c66175fb5d96a5e8fb14b58a</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.60_1600_202601062324</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.3.500(CN01)<br><details><summary>MD5</summary><code>0f2a5043def5b99ae0903db69d932bff</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.60_1600_202601062326</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.2.400(CN01)<br><details><summary>MD5</summary><code>e042339a7da51959fe282be90058b9ac</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.55_1550_202512071933</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.2.400(CN01)<br><details><summary>MD5</summary><code>d6133146502d44b3a9795d2686f0b06c</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.55_1550_202512071932</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>ed1c8881ce80db440b9e8c7f9e8930ad</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.52_1520_202511091957</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.1.301(CN01)<br><details><summary>MD5</summary><code>41e50bbe474aab4c7cfaf60eef6d218e</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.52_1520_202511091956</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKU110_16.0.0.212(CN01)<br><details><summary>MD5</summary><code>e7f05dde5b3680fc0cffd25ef26f557d</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.49_1490_202510250035</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_16.0.0.212(CN01)<br><details><summary>MD5</summary><code>3d758b4da350de2dca8a6825984d5486</code></details><br><details><summary>OTA Seed</summary><code>PKJ110_11.C.49_1490_202510250036</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKJ110_15.0.1.622(CN01)<br><details><summary>MD5</summary><code>5d178867bdd6a4d9a246ea5cf5ce810e</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.C.70_1700_202605302245</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKU110_15.0.1.622(CN01)<br><details><summary>MD5</summary><code>3757532de82a0cb50256a0701438d868</code></details><br><details><summary>OTA Seed</summary><code>PKU110_11.A.63_0630_202509191810</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>


---

### Oppo Find N6

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Singapore | CPH2765 | CPH2765_17.0.2.301(EX01)<br><details><summary>MD5</summary><code>5ff66e33811c539a55d9814d70cbdbbd</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.27_1270_202612072208</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Taiwan | CPH2765 | CPH2765_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>62c4845baf7f305531c04da7f34220ef</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.25_1250_202611052054</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| Thailand | CPH2765 | CPH2765_17.0.2.301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>efad6ab53f5f1fad550d6b38dfe6095a</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.27_1270_202612072208</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Japan | CPH2765 | CPH2765_17.0.2.301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>66c1d74e3174d53e5f24d92f31b07a38</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.27_1270_202612072208</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Asia Pacific | CPH2765 | CPH2765_17.0.2.301(EX01)<br><details><summary>MD5</summary><code>3fe082b09e9b84d1d92afcfee9b93e55</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.27_1270_202612072208</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| Oceania | CPH2765 | CPH2765_17.0.1.201(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>51cdc469cd333f0a549aa6a47125203c</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.25_1250_202611052054</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Saudi Arabia | CPH2765 | CPH2765_17.0.2.301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>5cffd8ff9d6c340025c49da8429fdcaa</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.27_1270_202612072208</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| China | PLP110 | PLP110_17.0.2.301(CN01)<br><details><summary>MD5</summary><code>ccc6adcc1f63d8e5286417f421ff034a</code></details><br><details><summary>OTA Seed</summary><code>PLP110_11.C.45_1450_202612030016</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2765_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>2bf200262d88b094d2fcf12872899c5c</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.23_1230_202610181524</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-01 | ✅ Safe |
| CPH2765_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>a837a9c58da76881f37802302e9fe020</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.A.40_0400_202608031322</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Taiwan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2765_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>1afc003fdb2606c482fc419cb21a0bc0</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.23_1230_202610181524</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2765_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>4ae9439d37ca0931bde305cf568180ff</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.A.40_0400_202608031322</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Asia Pacific History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2765_17.0.0.101(EX01)<br><details><summary>MD5</summary><code>0b321eb8a69298a4847ed51d4bbe109b</code></details><br><details><summary>OTA Seed</summary><code>CPH2765_11.C.23_1230_202610181524</code></details> | 0 | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| CPH2765_16.0.10.500(EX01)<br><details><summary>OTA Seed</summary><code>CPH2765_11.A.40_0400_202608031322</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PLP110_17.0.1.201(CN01)<br><details><summary>MD5</summary><code>ccc6adcc1f63d8e5286417f421ff034a</code></details><br><details><summary>OTA Seed</summary><code>PLP110_11.C.45_1450_202612030016</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLP110_17.0.0.109(CN01)<br><details><summary>MD5</summary><code>718b018521b42342f3b10516cfd27638</code></details><br><details><summary>OTA Seed</summary><code>PLP120_11.C.43_1430_202611042323</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLP110_17.0.0.108(CN01)<br><details><summary>MD5</summary><code>335faa82e31703a1f7ff93f143cdeb21</code></details><br><details><summary>OTA Seed</summary><code>PLP110_11.C.43_1430_202611042322</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PLP110_16.0.10.500(CN01)<br><details><summary>MD5</summary><code>33ba71c280c17f97bef82e75e6df9d18</code></details><br><details><summary>OTA Seed</summary><code>PLP110_11.A.40_0400_202607292358</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |

</details>


---

### Oppo Find N5

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Singapore | CPH2671 | CPH2671_17.0.2.300(EX01)<br><details><summary>MD5</summary><code>257c98d11891a15326405af2e73c8fd0</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.13_2130_202612090000</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Malaysia | CPH2671 | CPH2671_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>c88a9431444b6009143cdc83e797430f</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.13_2130_202612090000</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Indonesia | CPH2671 | CPH2671_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7f8abf62d092ba1ce99f86ef9dbc0019</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.13_2130_202612090000</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Thailand | CPH2671 | CPH2671_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>a3a6b4dc5fec27bba784a058c06defc8</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.13_2130_202612090000</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Asia Pacific | CPH2671 | CPH2671_17.0.2.300(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>2e1f25983e33e7a38e3a3aa649358d71</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.13_2130_202612090000</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| Mexico | CPH2671 | CPH2671_17.0.1.201(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>c196eb526b8769592c9d4739bcf3e6f6</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.12_2120_202611130305</code></details> | **0** | Major: 3, Minor: 0 | 2027-01-02 | ✅ Safe |
| China | PKV110 | PKH120_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>0cd16ea3a0f291a5dfaa7250cd69f0e7</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.F.13_2130_202612080027</code></details> | **0** | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2671_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>80ca91ea0b71072a7cdf80c239577866</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.F.10_2100_202610210137</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2671_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>bde467205fde43f7df5ac1a025184d7a</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.C.93_1930_202609102128</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-12 | ✅ Safe |
| CPH2671_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>d6bbf5b42e24ed89966a7f0fcf23f7e8</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.C.92_1920_202608062206</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| CPH2671_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>98d7af91dde5fdab7fd4f257496abef4</code></details><br><details><summary>OTA Seed</summary><code>CPH2671_11.C.91_1910_202607050044</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| CPH2671_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>77b399cfe5dea020c6716b762e918e8d</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-21 | ✅ Safe |
| CPH2671_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>34c72aaa251dc629a48c24620357c49d</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-15 | ✅ Safe |
| CPH2671_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>84b434d3337990b381cb6de3898f7c8e</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-20 | ✅ Safe |
| CPH2671_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>de7a9e13bbc55161b557883f77edb1ca</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Malaysia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2671_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>c14f4e48a64f04b1d6cf5b13a11f993b</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-28 | ✅ Safe |
| CPH2671_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>1edf2774274923868a2f6b8c2b86776c</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2671_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>733a968e3de215a9d7dd563ee8ce4028</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2671_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>1f606836d260f514816df6c4c87807a2</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2671_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>0edcea298dc20df9d38ead82513b8ea9</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-15 | ✅ Safe |
| CPH2671_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>c8a5443551dceb21de9c27369a6dbae9</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-17 | ✅ Safe |
| CPH2671_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>228e24d61a2a79d5e6702aac2296e288</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-20 | ✅ Safe |
| CPH2671_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>01a344e7df285c3cc131bb2726620b73</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Indonesia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2671_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>58491fd54188e47f7f02b81059ec8da7</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2671_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>486f471d5064d2915f1fc9c74892d802</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-28 | ✅ Safe |
| CPH2671_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>e6df68c1aacf76a0291ea5caae2c61ed</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2671_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>4024c5acf2f9edb392e0ed68362ca884</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2671_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>0d2ba73fcc91ea3ed1a6a81e25d7462f</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2671_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>5ce70a466c48a317f2dab22530fb0ccc</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-14 | ✅ Safe |
| CPH2671_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>faccb1cc26ed509850fced49bd2dcc0d</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-15 | ✅ Safe |
| CPH2671_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>11fc5bc7dad9dd4b15d1166f0d42034f</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-19 | ✅ Safe |
| CPH2671_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>18f07a08f16946cd095decd8945ced7f</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-18 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Thailand History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2671_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>d8661b4b9bf1be27f812e7b2be0f2bc3</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2671_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>b617dfd534064d6ec663f01ae6682278</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-28 | ✅ Safe |
| CPH2671_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>a9a22e490aef24b01585aa3e821f175e</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2671_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>e33296552aaefd89bc9fca83d25a1891</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2671_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>1c2ffcff1fef5508ae5671af55b390c1</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2671_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>ff0f693dcd7adffbe45521538c3b53c1</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-15 | ✅ Safe |
| CPH2671_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>d0aa59cedacd7a5a8e87573fa23405a3</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-23 | ✅ Safe |
| CPH2671_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>00a4eb590b6d5ef63a39d4424855cf3a</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-20 | ✅ Safe |
| CPH2671_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>d7aa0bf5f0f86e68711f68f2ff8bc7c1</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Asia Pacific History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2671_17.0.1.201(EX01)<br><details><summary>MD5</summary><code>527a4a75b2a65a44b7df4d4ec8f1c2a8</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| CPH2671_17.0.0.100(EX01)<br><details><summary>MD5</summary><code>54eb1a28e1f5cd228b03f9cff3eeaab7</code></details> | 0 | Major: 3, Minor: 0 | 2026-10-31 | ✅ Safe |
| CPH2671_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>b52c480248f94cbcb96d839da9c5e525</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2671_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>1e1c9fd33374d2a62ee6e1a3e47a3fc1</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2671_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>46f6c34df964402edb2ca6fac66b59cf</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2671_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>0f5755ced8a65af32736b95c92870beb</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-21 | ✅ Safe |
| CPH2671_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>8d955f18c1e510ef9262453d042ed2f8</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-23 | ✅ Safe |
| CPH2671_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>86da73ef6fcfeca76e6c4ea80f543481</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-26 | ✅ Safe |
| CPH2671_16.0.2.401(EX01)<br><details><summary>MD5</summary><code>8092cdb0dcf5a44e27ff8b863bbcde89</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Mexico History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2671_16.0.10.600(EX01)<br><details><summary>MD5</summary><code>58b39b2d7b872905736e81568e20b015</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2671_16.0.10.500(EX01)<br><details><summary>MD5</summary><code>2f766372dfe8bab7634900521c5149f7</code></details> | 0 | Major: 3, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2671_16.0.9.400(EX01)<br><details><summary>MD5</summary><code>2696c70a51e83c0d4d5b49ec9c6790dc</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2671_16.0.8.300(EX01)<br><details><summary>MD5</summary><code>819c6644f79107bd3c363f5e36c603c7</code></details> | 0 | Major: 3, Minor: 0 | 2026-07-17 | ✅ Safe |
| CPH2671_16.0.7.200(EX01)<br><details><summary>MD5</summary><code>e7dc9a2123ac33f9ae1e810c85547291</code></details> | 0 | Major: 3, Minor: 0 | 2026-06-23 | ✅ Safe |
| CPH2671_16.0.5.700(EX01)<br><details><summary>MD5</summary><code>1dc9bb44e6e64ce0397434b2330f528d</code></details> | 0 | Major: 3, Minor: 0 | 2026-05-26 | ✅ Safe |
| CPH2671_16.0.1.302(EX01)<br><details><summary>MD5</summary><code>18d2e0aadec512467ad8f7b38c40d115</code></details> | 0 | Major: 3, Minor: 0 | 2026-03-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>China History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| PKH120_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>0cd16ea3a0f291a5dfaa7250cd69f0e7</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.F.13_2130_202612080027</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKH120_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>6c5ccc5006fc5db104cdfffc80ec55f1</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.F.12_2120_202611071952</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKH120_17.0.0.103(CN01)<br><details><summary>MD5</summary><code>340001b159e7cd2df87ed2d2e0908bd2</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.F.11_2110_202610072359</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH120_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>b8b3645ad387e7bab961909a3e352518</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.97_1970_202608041917</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH120_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>df8780bbebf60275031e6133215792d0</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.95_1950_202607021857</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH120_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>09ed251bdc89e81dd27b542c46967544</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.94_1940_202606021757</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKH120_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>85a1e88c2e223704109a0b43f8973402</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.93_1930_202604291023</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH120_16.0.2.401(CN01)<br><details><summary>MD5</summary><code>631ce46effd485ca83ffc38d274df0f4</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.72_1720_202512062355</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-31 | ✅ Safe |
| PKH120_16.0.1.302(CN01)<br><details><summary>MD5</summary><code>2f25e5db5a2d62973480e870ae8c35a6</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.69_1690_202511091558</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH120_16.0.0.208(CN01)<br><details><summary>MD5</summary><code>c8c678ba8ba5fbc86d22843764b83e8c</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.C.65_1650_202510250030</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH120_15.0.1.860(CN01)<br><details><summary>MD5</summary><code>c1a2fe4344127fbc641d768ee7cc536a</code></details><br><details><summary>OTA Seed</summary><code>PKH120_11.A.62_0620_202508222105</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKH110_17.0.2.300(CN01)<br><details><summary>MD5</summary><code>d23d8297aa95b2f153c3d29203fa754b</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.F.13_2130_202612080026</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-29 | ✅ Safe |
| PKH110_17.0.1.200(CN01)<br><details><summary>MD5</summary><code>f9a508d05016090da132fafc0f864f77</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.F.12_2120_202611071953</code></details> | 0 | Major: 3, Minor: 0 | 2026-12-13 | ✅ Safe |
| PKH110_17.0.0.103(CN01)<br><details><summary>MD5</summary><code>6f1a6e626ab63e74d2491f7dc6865f97</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.F.11_2110_202610072358</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.10.501(CN01)<br><details><summary>MD5</summary><code>d51c4e21408e351534edd4c0393d3e81</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.97_1970_202608041916</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.9.400(CN01)<br><details><summary>MD5</summary><code>b1e1a2befbc899c7aced3c56f49aee99</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.95_1950_202607021856</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.8.300(CN01)<br><details><summary>MD5</summary><code>5c65e5440765728b5f0f44c274e37354</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.94_1940_202606021756</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.7.200(CN01)<br><details><summary>MD5</summary><code>7392cc41ca8683a2a75f0c6fafbde175</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.93_1930_202604291022</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.3.500(CN01)<br><details><summary>MD5</summary><code>0f0d5e5ca45e64af32b99f7401d65a12</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.73_1730_202601070243</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.2.401(CN01)<br><details><summary>MD5</summary><code>00b0dede5abeff5658076861f2ea8792</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.72_1720_202512062354</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.1.302(CN01)<br><details><summary>MD5</summary><code>8fb8fbb2d3f009fe0e5ecc9e211736e0</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.69_1690_202511091559</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_16.0.0.208(CN01)<br><details><summary>MD5</summary><code>b2c749968762898844999f838b9a658f</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.C.65_1650_202510250034</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |
| PKH110_15.0.1.860(CN01)<br><details><summary>MD5</summary><code>367e3b4be47bcea04f101d4c4aefe5d1</code></details><br><details><summary>OTA Seed</summary><code>PKH110_11.A.62_0620_202508222050</code></details> | 0 | Major: 3, Minor: 0 | 2026-11-08 | ✅ Safe |

</details>


---

### Oppo Find N3

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Singapore | CPH2499 | CPH2499_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>94c8db6f5fe38e8ce98108661d9fffaf</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.H.23_3230_202611132048</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Taiwan | CPH2499 | CPH2499_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f4139ad9e51494b13b66b2cb51e9ffa5</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.H.23_3230_202611132048</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Malaysia | CPH2499 | CPH2499_17.0.0.100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>c80c220939d8c219150c47fdc17e1edb</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.J.11_4110_202611051346</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Indonesia | CPH2499 | CPH2499_17.0.0.100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>bcdb0e1979948f8b1728d6f67127069d</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.J.11_4110_202611051346</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Thailand | CPH2499 | CPH2499_17.0.0.100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>8251d4a1b3af1e01953dc060118a06c1</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.J.11_4110_202611051346</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Vietnam | CPH2499 | CPH2499_17.0.0.100(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>2fd3138ccfa4f81e21e0f553f4898e7c</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.J.11_4110_202611051346</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Oceania | CPH2499 | CPH2499_16.0.5.1302(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>7f6d1bc60c6c53fcd5625237508e048a</code></details><br><details><summary>OTA Seed</summary><code>CPH2499_11.H.23_3230_202611132048</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>05d72640f2f168b15eadf3db868c4386</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>96a7c2a09a54bacd80c5487e5463d022</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2499_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>a5b87ecebdb06a2023b9487c6a1d71aa</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-27 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>b7b3a230dfe513127dbb292ed6b045b0</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-29 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>0d6ec3447fd78d448810857cdb0b2d5b</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-21 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Taiwan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>08cc253f73edcbef57f921eb3a6df02a</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>9161dcb8b8674ff6a9dd0d2d23411aeb</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2499_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>1d4fe18caac4bb9765ea20ce8cf61ed7</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-27 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>9bfc00e1335a3f6dab6ccdeacf242d65</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-29 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>202302d926d361279622913314cf2c6c</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-23 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Malaysia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>e3724b6c13cda35afbb688e1d48200bd</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>2f21937ce7c57b4c4723c4e738ea1b7f</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2499_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>0c6a6e3fec7272d22e52ec8bae493b85</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-24 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>19cc7654da5c2e342268ab804c8fb464</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-29 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>f9cbe5cdb1cda3f8a1fa46e7a60c3bfe</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-23 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Indonesia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>27236769e06df5c2c09d6b2953177b0e</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>48b00ad3baf9688eb505d41ac8cf77a3</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2499_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>f591f86724bc3a090e2ba75412c5dd0f</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-21 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>c7978bb9b21f5ab05179ce1957e1e7fa</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-26 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>fe33546e7733610b7b0e39a49d0f923f</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-17 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Thailand History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>53f1723df2fb0fc0806fe860d4df9713</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>7e4bdd74c76e6964d1a1bed5f33fa3fb</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2499_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>4725bd55759c2c2c287292fa965333ec</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-24 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>7be67cb2c369073250877959ca0ca104</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-29 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>b7cfb500593a0367872fbf860d1d31f5</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-21 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Vietnam History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>7c6c4b1ef76b0d84a3682e4f38018b0e</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>51981794f4adc9f9ad78d7604233ff17</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-09 | ✅ Safe |
| CPH2499_16.0.5.701(EX01)<br><details><summary>MD5</summary><code>13128119a7102eee679bd6215dcedc0a</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-24 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>08baa3b9dc0fbf4f56897da909dddb18</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-29 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>fa577cadcd61718f70d11d12bce8f3ee</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-21 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Oceania History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2499_16.0.5.1301(EX01)<br><details><summary>MD5</summary><code>411796f003e891558ef27887d11c847a</code></details> | 0 | Major: 2, Minor: 0 | 2026-10-10 | ✅ Safe |
| CPH2499_16.0.5.1002(EX01)<br><details><summary>MD5</summary><code>85bc2a1a28da96b6b0e24f73a477f671</code></details> | 0 | Major: 2, Minor: 0 | 2026-09-30 | ✅ Safe |
| CPH2499_16.0.3.505(EX01)<br><details><summary>MD5</summary><code>d16a29224fce0f371833e7077dd6e389</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-28 | ✅ Safe |
| CPH2499_16.0.3.500(EX01)<br><details><summary>MD5</summary><code>c5977aa2232a230e43012cc872dd9109</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-24 | ✅ Safe |
| CPH2499_16.0.0.203(EX01)<br><details><summary>MD5</summary><code>1c4c4bcffbef770d54aff9d8f569ffb1</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-11 | ✅ Safe |

</details>


---

### Oppo Find X5 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | CPH2305 | CPH2305_16.0.3.540(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>95f41d7cc4a0c8c5423141c825ad11a9</code></details><br><details><summary>OTA Seed</summary><code>CPH2305_11.J.95_4950_202606171915</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Singapore | CPH2305 | CPH2305_16.0.3.540(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>c1736dbe94ad08bf5e5c4bfa35991dad</code></details><br><details><summary>OTA Seed</summary><code>CPH2305_11.J.95_4950_202606171914</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Taiwan | CPH2305 | CPH2305_16.0.3.540(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>e176ca4a48fccb9325fc7f1f005cabe7</code></details><br><details><summary>OTA Seed</summary><code>CPH2305_11.J.95_4950_202606171914</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Oceania | CPH2305 | CPH2305_15.0.0.1301(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>3f6ea5e51cd36086013baf858c5a2f76</code></details><br><details><summary>OTA Seed</summary><code>CPH2305_11.H.88_3880_202510140918</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |
| Egypt | CPH2305 | CPH2305_11_A.19 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>f61010fa1d6349cc6e8000f62c70b670</code></details><br><details><summary>OTA Seed</summary><code>CPH2305_11.A.19_0190_202205142237</code></details> | **0** | Major: 2, Minor: 0 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2305_16.0.3.530(EX01)<br><details><summary>MD5</summary><code>1ff5e52026570e90a54f20253c4ec461</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-06 | ✅ Safe |
| CPH2305_16.0.3.510(EX01)<br><details><summary>MD5</summary><code>4d50d6bc4def5cba0d05351c842670e8</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-01 | ✅ Safe |
| CPH2305_15.0.0.1303(EX01)<br><details><summary>MD5</summary><code>e242b3d05c10cdfeeda73d70656b8ef5</code></details> | 0 | Major: 2, Minor: 0 | 2026-04-14 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Singapore History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2305_16.0.3.501(EX01)<br><details><summary>MD5</summary><code>2409c487fa9f44fd5b9aee130fabc8c9</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-06 | ✅ Safe |
| CPH2305_15.0.0.1301(EX01)<br><details><summary>MD5</summary><code>81aa48b49783dffec339e362edeb230b</code></details> | 0 | Major: 2, Minor: 0 | 2026-02-25 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Taiwan History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2305_16.0.3.510(EX01)<br><details><summary>MD5</summary><code>cad47f9b17760e4549cbb82af3c85b13</code></details> | 0 | Major: 2, Minor: 0 | 2026-07-01 | ✅ Safe |
| CPH2305_15.0.0.1301(EX01)<br><details><summary>MD5</summary><code>f872fdd23787fec04579586d7a34ac20</code></details> | 0 | Major: 2, Minor: 0 | 2026-03-30 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Oceania History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2305_11_A.22<br><details><summary>MD5</summary><code>d47d75e64707954fece8083ddb3c5437</code></details> | 0 | Major: 2, Minor: 0 | 2026-05-07 | ✅ Safe |

</details>


---

### Oppo Find X5

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | CPH2307 | CPH2307_15.0.0.1600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>20be102d02050e2f3196002dd2dbb235</code></details><br><details><summary>OTA Seed</summary><code>CPH2307_11.H.40_4400_202601301337</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Oceania | CPH2307 | CPH2307_15.0.0.1600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>ef848a79fe3b2132f11f25a957e64204</code></details><br><details><summary>OTA Seed</summary><code>CPH2307_11.H.40_4400_202601301336</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Egypt | CPH2307 | CPH2307_15.0.0.1600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>724e5d2087efbc09a1d026ba2e4f9b1c</code></details><br><details><summary>OTA Seed</summary><code>CPH2307_11.H.40_4400_202601301336</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Saudi Arabia | CPH2307 | CPH2307_15.0.0.1600(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>b6b548ff233981101c5ea32695904853</code></details><br><details><summary>OTA Seed</summary><code>CPH2307_11.H.40_4400_202601301336</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

<details>
<summary>📜 <b>Europe History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2307_15.0.0.1304(EX01)<br><details><summary>MD5</summary><code>49b35b780091e214da73b2ba51034c8c</code></details> | 0 | Major: 0, Minor: 120 | 2026-02-26 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Oceania History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2307_15.0.0.1302(EX01)<br><details><summary>MD5</summary><code>fbf19255ade70753b33e310b1dbd35c3</code></details> | 0 | Major: 0, Minor: 120 | 2026-03-02 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Egypt History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2307_15.0.0.1302(EX01)<br><details><summary>MD5</summary><code>9ca6d58709b963d43df51a90a08e2128</code></details> | 0 | Major: 0, Minor: 120 | 2026-02-24 | ✅ Safe |

</details>

<details>
<summary>📜 <b>Saudi Arabia History</b> (click to expand)</summary>

| Firmware Version | ARB | OEM Version | Last Seen | Safe |
|:---|:---|:---|:---|:---|
| CPH2307_15.0.0.1302(EX01)<br><details><summary>MD5</summary><code>7b946f15e2b828d937db541b0586897b</code></details> | 0 | Major: 0, Minor: 120 | 2026-02-27 | ✅ Safe |

</details>


---

### Oppo Find X3 Pro

| Region | Model | Firmware Version | ARB Index | OEM Version | Last Checked | Safe |
|:---|:---|:---|:---|:---|:---|:---|
| Europe | CPH2173 | CPH2173_14.0.0.2102(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>8a25a2dfec23572c0639ac8d7af60b73</code></details><br><details><summary>OTA Seed</summary><code>CPH2173_11.H.14_4140_202510111643</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Singapore | CPH2173 | CPH2173_14.0.0.2102(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>39172c06874c9293516d064b282926ac</code></details><br><details><summary>OTA Seed</summary><code>CPH2173_11.H.14_4140_202510111642</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |
| Taiwan | CPH2173 | CPH2173_14.0.0.2102(EX01) 🧩 **ARB checked from incremental**<br><details><summary>MD5</summary><code>aa0e5a078cb07fbd7c87214ee016a830</code></details><br><details><summary>OTA Seed</summary><code>CPH2173_11.H.14_4140_202510111642</code></details> | **0** | Major: 0, Minor: 120 | 2027-01-02 | ✅ Safe |

---

## 🤖 On-Demand ARB Checker

You can check the ARB index of any OnePlus Ozip/Zip URL manually using our automated workflow.

### How to use:
1. Go to the [Issues Tab](https://github.com/Bartixxx32/OnePlus-antirollchecker/issues).
2. Click **"New Issue"**.
3. Set the **Title** to start with `[CHECK]` (e.g., `[CHECK] OnePlus 12 Update`).
4. Paste the **Firmware Download URL** (direct link ending in `.zip`) in the description.
5. Click **"Submit New Issue"**.

The bot will automatically pick up the request, analyze the firmware, and post the results as a comment on your issue.

---

## 🌐 OOS Downloader API

Need direct download URLs for OnePlus firmware? Use our **OOS Downloader API**!

🌐 **API Endpoint**: [https://oosdownloader-gui.fly.dev/](https://oosdownloader-gui.fly.dev/)

Our OOS Downloader API provides direct, signed download URLs for OnePlus OTA firmware files by leveraging the [OS Updater API](https://play.google.com/store/apps/details?id=com.arjanvlek.oxygenupdater).

---

## Credits

- **Payload Extraction**: [otaripper](https://github.com/syedinsaf/otaripper) by syedinsaf
- **Payload Extraction (Fallback)**: [payload-dumper-go](https://github.com/ssut/payload-dumper-go) by ssut
- **ARB Extraction**: [arbextract](https://github.com/koaaN/arbextract) by koaaN
- **API for CN variants**: [roms.danielspringer.at](https://roms.danielspringer.at/) by Daniel Springer
- **Firmware API**: [OS Updater](https://play.google.com/store/apps/details?id=com.arjanvlek.oxygenupdater)

---

## 📱 Android App

Prefer a native mobile experience? We have an official Android app on F-Droid! Check firmware statuses, view ARB indices, and stay protected directly from your phone.

[<img src="https://f-droid.org/badge/get-it-on.png"
    alt="Get it on F-Droid"
    height="80">](https://f-droid.org/packages/com.bartixxx.oneplusarbchecker/)

## 💬 Community & Support

- **Telegram Group:** [@oneplusarbchecker](https://t.me/oneplusarbchecker)

> **Important:** The bot **only** works within this group to prevent spam and ensure availability. DM checks are disabled.

---
*Last updated: 2027-01-02 05:50 UTC*