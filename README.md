# Crisis Communications Template Generator

A user-friendly web application for generating professional crisis communications templates. Built with Vite, React, TypeScript, and Material UI.

## Features

### Key Capabilities
- Structured form for professional crisis communications
- Required field validation with clear error messaging
- Formatted output with automatic omission of empty optional fields
- One-click copy-to-clipboard functionality
- Export to file functionality
- Responsive design for desktop and mobile
- Accessible interface with proper ARIA labels
- Modern Material UI design system

### Form Fields
- **Executive Summary Title** (Optional) - Always shows "Executive Summary" header
- **Current Status** (Required)
- **Current Impact** (Required)
- **Actions Underway** (Optional)
- **Next Steps** (Optional)
- **CXC Status** (Optional)
- **Next Update** (Optional)

## Getting Started

### Prerequisites
- Node.js (version 16 or higher)
- npm or yarn package manager

### Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd crisis-communications
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```

4. **Open your browser**
   Navigate to `http://localhost:5173` to view the application

### Available Scripts

- `npm run dev` - Start development server with hot reload
- `npm run build` - Build the application for production
- `npm run preview` - Preview the production build locally
- `npm run lint` - Run ESLint for code quality checks

## Installing as a Standalone App

This Crisis Communications Generator can be installed as a standalone app on your device for quick access:

### 📱 **Mobile Installation (iOS/Android):**
1. Open the app in Safari (iOS) or Chrome (Android)
2. Tap the Share button (iOS) or Menu button (Android)
3. Select "Add to Home Screen"
4. Confirm the installation
5. The app icon will appear on your home screen

### 💻 **Desktop Installation (Chrome/Edge):**
1. Open the app in Chrome or Edge
2. Look for the install icon (⊕) in the address bar
3. Click "Install Crisis Communications Generator"
4. The app will be installed and accessible from your applications menu
5. You can also access it from chrome://apps

### ⚡ **PWA Features:**
- **Offline Access**: Works without internet connection after first load
- **App-like Experience**: Runs in its own window without browser UI
- **Quick Launch**: Direct access from home screen or applications menu
- **Shortcuts**: Quick access to "Quick Comms" and "Normal Comms" modes
- **Automatic Updates**: Updates automatically when new versions are available

## Usage

1. **Fill Required Fields**
   - Complete all required fields (marked with *)
   - The form will show validation errors for missing required fields

2. **Add Optional Information**
   - Fill optional fields as needed
   - Empty optional fields will be automatically omitted from the output
   - Executive Summary header will always appear, even if title is left blank

3. **Generate and Copy**
   - Click "Generate" to create the formatted template
   - Use "Copy to Clipboard" to quickly share the communication
   - Use "Export to File" to download as a text file

### Output Format

Generated communications use a structured format with:
- **Underlined headers** for Executive Summary, CXC Status, and Next Update sections
- **Bullet points (•)** for all content lines
- **Automatic omission** of empty optional fields

#### Example Output:
```
Executive Summary: Increased Volcano Activity near MXC - Informational
====================================================================

• Popocatepetl Volcano is on Phase-3 Yellow alert (Medium)
• Moderated ash rain and explosion activity were observed in a 7.5-mile radius

• No impact to CXC Centers now
• 10 TAC engineers, 20 PS engineers in radius

• Managers advised to reach out
• Monitoring ongoing

• CPR will continue to monitor
• Further communication if activity increases

CXC Status
==========
• No Impact on CXC Centers
• MXC Site remains under watch

Next Update
===========
• Further communication will be sent if activity increases
```

## Technology Stack

- **Frontend Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **UI Library**: Material UI (MUI)
- **Styling**: CSS-in-JS with Emotion
- **Icons**: Material UI Icons
- **Form Handling**: React hooks with validation
- **Code Quality**: ESLint with TypeScript rules

## Stretch Goals Implemented

### ✅ Export to File
- Click the download icon next to the copy button to export generated communications as a `.txt` file
- Files are automatically named with the current date for organization

### ✅ Local Storage Persistence
- Form data is automatically saved to local storage when you generate a communication
- Your last submission is restored when you reload the page
- Includes both form data and selected communication mode

### ⚠️ Dark Mode (Future Enhancement)
- Dark mode support can be added by extending the Material UI theme
- Currently uses a clean, professional light theme optimized for readability

## Browser Compatibility

- Modern browsers with ES6+ support
- Chrome 63+, Firefox 58+, Safari 11.1+, Edge 79+
- Requires JavaScript enabled
- Responsive design works on desktop, tablet, and mobile devices

## Contributing

This project follows clean code practices and uses TypeScript for type safety. When contributing:

1. Maintain the existing code style and TypeScript patterns
2. Ensure all form validations continue to work properly
3. Test responsive design on different screen sizes
4. Verify accessibility features remain intact
5. Run `npm run lint` before submitting changes

## License

This project is available under the MIT License.
