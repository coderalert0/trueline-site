---
title: Print Tattoo Stencils on a Phomemo M08F from iPhone or iPad · Trueline
description: How to print a tattoo stencil at its real size on a Phomemo M08F over Bluetooth from an iPhone or iPad, with darkness, paper and troubleshooting.
h1: Printing tattoo stencils on a Phomemo M08F from an iPhone or iPad
nav: Phomemo M08F stencils
answer: In Trueline, open the stencil, tap Print, choose Phomemo M08F under Printer and tap Print over Bluetooth. Trueline finds the printer, tells you when to close the lid and put each sheet in, and prints the stencil at the width you typed, on A4 or US Letter thermal stencil paper. Close the Phomemo app first: the printer talks to one app at a time.
related: thermal-stencil-printer-iphone, print-a-tattoo-stencil-at-the-right-size, how-to-make-a-tattoo-stencil-from-a-photo
---
The Phomemo M08F is a portable thermal printer that takes A4 or US Letter sheets. With thermal stencil (transfer) paper in it, it prints a tattoo stencil without ink: the print head heats the paper where the lines go. Trueline drives it directly over Bluetooth, so the stencil goes from the editor to the paper without another app and without losing its size.

## Before you print

- **Charge the printer and turn it on.** Keep it close to the iPhone or iPad.
- **Close the Phomemo app.** The M08F talks to one app at a time; if Phomemo's app is connected, Trueline can't find the printer.
- **Allow Bluetooth for Trueline.** iOS asks the first time you tap Print over Bluetooth. If you said no, turn it on in Settings › Trueline.
- **Match the paper.** In Print, set Paper to A4 or US Letter, the size of the sheets you load.

## Print the stencil

1. Open the stencil and set its width in inches or centimetres. The rulers along the stencil show the size it will print at.
2. Tap **Print**, then choose **Phomemo M08F** under Printer.
3. Tap **Print over Bluetooth**. Trueline connects, checks the lid and the paper, and tells you when to put each sheet in.
4. Keep Trueline open while it prints. A sheet takes about a minute. A design bigger than the sheet is split across several sheets with overlap and crosshairs, and Trueline asks for each one.

Printer darkness (in Print) sets how much heat the printer uses. Transfer paper needs it dark, which is the setting Trueline starts with; turn it down only if lines spread.

## Getting clean lines on thermal paper

- **Big solid black areas** blob or smear on thermal printers. Trueline warns you when a stencil has them; turn on **Hollow out solid black** to keep just their outline, or hollow one area with Touch up › Hollow.
- **Print a test strip** (Print › Print a test strip) once. It shows which line weights hold solid and which gaps stay open on your printer and paper, so you know the finest line to use.
- **Check the line weight.** Under Line weight, the editor shows how wide the lines will be on skin in millimetres at the size you set.

## If it doesn't work

- **Trueline can't find the printer:** turn it off and on, close the Phomemo app, make sure Bluetooth is on and allowed for Trueline, and keep the printer close.
- **A sheet stopped part way:** turn the printer off and on and tap Print sheet again for that sheet.
- **You'd rather use Phomemo's app:** in Print, share the PDF or image to the Phomemo app instead. Trueline makes the image exactly as wide as the paper at the printer's 203 dpi, so printing at 100% there keeps the size.

Trueline's M08F printing was written from a public description of how the printer receives images over Bluetooth (the open-source phomemo-driver project); none of that project's code is used. If something prints wrong, email support with the printer model: a person answers.

## Frequently asked questions

### Do I need the Phomemo app to print a stencil on the M08F?

No. Trueline prints to the M08F over Bluetooth itself. The Phomemo app is only needed if you prefer to print from it, and it has to be closed while Trueline prints.

### What paper does the M08F take for stencils?

A4 or US Letter sheets. For tattoo stencils, use thermal stencil (transfer) paper of that size, and set the same size under Paper in Trueline's Print screen.

### Will the stencil print at the size I set?

Yes. Trueline sends the printer an image at its own resolution (203 dots per inch) and the exact width you typed, and every sheet has a ruler you can measure.

### Can I print a big piece on the M08F?

Yes. A design wider or taller than the sheet is split across several sheets with overlap and crosshairs to line them up, labelled A1, A2 and so on. Any one sheet can be printed again.

## Sources

- [Phomemo (the printer's maker)](https://phomemo.com/)
- [phomemo-driver: open-source description of Phomemo Bluetooth printers](https://github.com/PassionateBytes/phomemo-driver)
- [Thermal printing (Wikipedia)](https://en.wikipedia.org/wiki/Thermal_printing)
