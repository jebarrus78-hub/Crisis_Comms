# Crisis Communications Generator - Standalone Edition

A fully self-contained, browser-based application for generating professional crisis communications templates. This standalone version requires no installation, no server, and no internet connection to run.

## 🚀 Quick Start

### Option 1: Double-Click to Launch
- **Windows**: Double-click `Launch-Standalone.bat`
- **Mac/Linux**: Double-click `Launch-Standalone.sh` 
- **PowerShell**: Right-click `Launch-Standalone.ps1` → "Run with PowerShell"

### Option 2: Open Directly
Double-click the `Crisis-Communications-Standalone.html` file to open it in your default browser.

## 📋 Features

- **✅ Complete Standalone**: Single HTML file with everything embedded
- **✅ Cross-Platform**: Works on Windows, Mac, and Linux
- **✅ No Installation Required**: Just download and run
- **✅ Offline Capable**: No internet connection needed after opening
- **✅ Professional Templates**: Generates formatted crisis communications
- **✅ Form Validation**: Ensures all required fields are completed
- **✅ Copy to Clipboard**: One-click copying of generated content
- **✅ Export to File**: Save communications as text files
- **✅ Responsive Design**: Works on desktop, tablet, and mobile
- **✅ Auto-Formatting**: Automatically formats content with bullets and sections

## 🎯 How to Use

1. **Launch the Application**
   - Use one of the launcher scripts or open the HTML file directly

2. **Fill Out the Form**
   - **Executive Summary Title** (Optional): Brief title for your communication
   - **Current Status** (Required): Describe the current situation
   - **Current Impact** (Required): Explain the impact on operations/customers
   - **Actions Underway** (Required): What's being done right now
   - **Next Steps** (Required): Immediate next actions planned
   - **CXC Status** (Required): Status of the Customer Experience Center
   - **Next Update** (Optional): When the next communication will be sent

3. **Generate Communication**
   - Click the "Generate" button to create your formatted communication
   - The system will validate all required fields before generating

4. **Use Your Communication**
   - Copy to clipboard for pasting into emails/documents
   - Download as a text file for saving/sharing
   - The content is automatically formatted with proper sections and bullet points

## 🔧 Technical Details

- **Technology**: Pure HTML5, CSS3, and JavaScript
- **Dependencies**: None (completely self-contained)
- **File Size**: ~50KB for the entire application
- **Browser Support**: Modern browsers (Chrome, Firefox, Safari, Edge)
- **Storage**: Uses localStorage to save your last submission (optional)

## 📁 File Structure

```
Crisis-Communications-Standalone.html  # Main application file
Launch-Standalone.sh                   # Mac/Linux launcher
Launch-Standalone.bat                  # Windows batch launcher  
Launch-Standalone.ps1                  # PowerShell launcher
README-Standalone.md                   # This documentation
```

## 🆘 Troubleshooting

### Application Won't Open
- **Problem**: HTML file won't open in browser
- **Solution**: Right-click → "Open with" → Choose your browser

### Launchers Don't Work
- **Mac/Linux**: Make sure the .sh file has execute permissions
  ```bash
  chmod +x Launch-Standalone.sh
  ```
- **Windows**: Try running as Administrator if needed
- **PowerShell**: You may need to allow script execution:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

### Copy/Paste Not Working
- **Modern browsers**: The app uses the Clipboard API
- **Older browsers**: Falls back to manual selection method
- **Solution**: If copy fails, manually select and copy the generated text

### Form Validation Issues
- **Required fields**: Must be filled out (marked with red asterisk)
- **Empty submissions**: System will show error messages
- **Solution**: Fill out all required fields before clicking Generate

## 💡 Tips for Best Results

1. **Be Specific**: Provide clear, specific information in each field
2. **Use Multiple Lines**: Press Enter to create multiple bullet points
3. **Professional Language**: Use formal business communication tone
4. **Regular Updates**: Use the "Next Update" field to set expectations
5. **Save Your Work**: The app remembers your last submission locally

## 🔒 Privacy & Security

- **No Data Collection**: Application doesn't send data anywhere
- **Local Storage Only**: Data stays on your computer
- **No Network Requests**: Fully offline after initial load
- **Self-Contained**: No external dependencies or tracking

## 📞 Distribution

This standalone application can be:
- **Shared via Email**: Send the HTML file as an attachment
- **Distributed on USB**: Copy to flash drives for offline use  
- **Hosted Internally**: Place on company intranets
- **Archived**: Save for future use without worrying about dependencies

## 🎨 Customization

The standalone HTML file can be customized by editing:
- **Colors**: Modify the CSS color variables
- **Branding**: Change the title and styling
- **Fields**: Add or remove form fields as needed
- **Templates**: Adjust the output formatting logic

---

**Version**: Standalone 1.0  
**Created**: 2025  
**License**: For organizational crisis communication use  
**No warranty**: Use at your own risk for business communications
