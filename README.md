# ASCII Art Photo Converter 🖼️➡️🔤

Convert any photo into ASCII art directly in your Termux terminal — grayscale or full color!

## Features

- 🎨 Full-color ASCII art (uses real image colors)
- ⚫ Classic grayscale ASCII art
- 📏 Auto-fits your terminal width, or set a custom width
- 💾 Save output as a `.txt` file

## Installation (Termux)

```bash
pkg update -y
pkg install python git -y
git clone https://github.com/mohiuddinramzan2/ascii-art-converter.git
cd ascii-art-converter
pip install -r requirements.txt
```

## Usage

**Basic grayscale conversion:**
```bash
python ascii_art.py photo.jpg
```

**Color conversion (recommended, looks best!):**
```bash
python ascii_art.py photo.jpg --color
```

**Custom width:**
```bash
python ascii_art.py photo.jpg --color -w 100
```

**Save to a text file:**
```bash
python ascii_art.py photo.jpg -o result.txt
```

## Getting a photo onto your phone for Termux

```bash
termux-setup-storage
cp ~/storage/downloads/your_photo.jpg .
python ascii_art.py your_photo.jpg --color
```

## Tips

- Portrait or square photos with clear subjects work best.
- Smaller terminal font size = bigger, more detailed ASCII art.
- Use `--color` for photos, plain grayscale often looks better for simple logos or line art.
