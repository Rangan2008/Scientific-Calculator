# 🧮 Scientific Calculator - Modern Streamlit App

A beautiful, modern scientific calculator with an elegant UI built using Streamlit. Perfect for complex mathematical calculations with a sleek, user-friendly interface.

![Calculator](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## ✨ Features

- 🎨 **Modern UI** with gradient backgrounds and smooth animations
- 🔢 **Full Scientific Calculator** functionality
- 📝 **Memory Functions** (MC, MR, M+)
- 📜 **Calculation History** tracking
- ⌨️ **Keyboard Input** support
- 🎯 **Safe Expression Evaluation** (no security risks)
- 📱 **Responsive Design** works on all screen sizes

## 🚀 Supported Functions

### Trigonometric
- `sin()`, `cos()`, `tan()`
- `asin()`, `acos()`, `atan()`

### Logarithmic
- `log()` - Natural logarithm
- `log10()` - Base 10 logarithm

### Advanced
- `sqrt()` - Square root
- `factorial()` - Factorial
- `pow()`, `**` - Power/Exponentiation
- `abs()` - Absolute value
- `ceil()`, `floor()` - Ceiling and floor functions

### Constants
- `pi` - π (3.14159...)
- `e` - Euler's number (2.71828...)

## 📦 Installation

### Requirements
- Python 3.8 or higher
- Streamlit 1.28.0 or higher

### Setup

1. Clone or download this repository

2. Install dependencies:
```powershell
pip install -r requirements.txt
```

## 🎮 Usage

### Run Locally

```powershell
streamlit run calculator.py
```

The app will automatically open in your default browser at `http://localhost:8501`

### Using the Calculator

1. **Button Input**: Click on number and function buttons
2. **Keyboard Input**: Type directly in the expression field
3. **Calculate**: Press "=" button or Enter key
4. **Memory Functions**:
   - **MC**: Clear memory
   - **MR**: Recall memory value
   - **M+**: Add current value to memory
5. **Clear Functions**:
   - **C**: Clear current input
   - **AC**: Clear all (input + history)
   - **←**: Backspace/Delete last character

### Example Calculations

```
sin(pi/2)           → 1.0
cos(0)              → 1.0
log10(100)          → 2.0
sqrt(16)            → 4.0
factorial(5)        → 120
2**8                → 256
(5 + 3) * 2         → 16
```

## 🌐 Hosting on Streamlit Cloud

1. **Push to GitHub**:
   ```powershell
   git init
   git add .
   git commit -m "Scientific Calculator"
   git push origin main
   ```

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository and branch
   - Set main file path: `calculator.py`
   - Click "Deploy"

3. Your calculator will be live at: `https://[your-app-name].streamlit.app`

## 🔒 Security

This calculator uses safe expression evaluation with a whitelist of allowed mathematical functions. Arbitrary code execution is blocked to prevent security vulnerabilities.

## 🎨 Customization

You can customize the calculator's appearance by modifying the CSS in the `st.markdown()` section at the top of `calculator.py`. Change:
- Colors and gradients
- Button styles
- Font sizes
- Border radius and shadows

## 📝 Notes

- All calculations are performed using Python's `math` module
- Division by zero and invalid operations show friendly error messages
- History shows the last 10 calculations
- Results are formatted to remove unnecessary trailing zeros

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📄 License

This project is open source and available under the MIT License.

---

Made with ❤️ using Streamlit

