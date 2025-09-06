import React, { useState } from 'react';
import {
  Container,
  Paper,
  Typography,
  TextField,
  Button,
  Box,
  Alert,
  Divider,
  IconButton,
  Snackbar,
  ThemeProvider,
  createTheme,
} from '@mui/material';
import { ContentCopy, Download } from '@mui/icons-material';
import './App.css';

const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
  },
  typography: {
    h4: {
      fontWeight: 600,
      marginBottom: '1rem',
    },
    h6: {
      fontWeight: 500,
      marginBottom: '0.5rem',
    },
  },
});

interface FormData {
  executiveSummaryTitle: string;
  currentStatus: string;
  currentImpact: string;
  actionsUnderway: string;
  nextSteps: string;
  cxcStatus: string;
  nextUpdate: string;
}

interface PlaceholderData {
  executiveSummaryTitle: string;
  currentStatus: string;
  currentImpact: string;
  actionsUnderway: string;
  nextSteps: string;
  cxcStatus: string;
  nextUpdate: string;
}

const normalCommPlaceholders: PlaceholderData = {
  executiveSummaryTitle: "Increased Volcano Activity near MXC - Informational",
  currentStatus: "Popocatepetl Volcano is on Phase-3 Yellow alert (Medium), and moderated ash rain and explosion activity were observed in a 7.5-mile radius.",
  currentImpact: "RCDN5 is fully powered for both AC and DC. CXC Lab teams and COE (Center of Excellence) have successfully powered on all equipment and are functioning normally.",
  actionsUnderway: "Managers advised to reach out, monitoring ongoing.",
  nextSteps: "TAC BFT is meeting to discuss the response plan. Further communication will be sent once the discussion is completed:",
  cxcStatus: "The long-term solution will be implemented before June 2024, next steps will be communicated before the next maintenance window.",
  nextUpdate: "Further communication will be sent if activity increases."
};

function SimpleApp() {
  const [formData, setFormData] = useState<FormData>({
    executiveSummaryTitle: '',
    currentStatus: '',
    currentImpact: '',
    actionsUnderway: '',
    nextSteps: '',
    cxcStatus: '',
    nextUpdate: ''
  });
  const [errors, setErrors] = useState<string[]>([]);
  const [output, setOutput] = useState<string>('');
  const [showCopySuccess, setShowCopySuccess] = useState(false);

  const currentPlaceholders = normalCommPlaceholders;

  const handleInputChange = (field: keyof FormData) => {
    return (event: React.ChangeEvent<HTMLInputElement>) => {
      setFormData(prev => ({
        ...prev,
        [field]: event.target.value
      }));
      // Clear errors when user starts typing
      if (errors.length > 0) {
        setErrors([]);
      }
    };
  };

  const validateForm = (): boolean => {
    const newErrors: string[] = [];
    
    if (!formData.currentStatus.trim()) {
      newErrors.push('Current Status is required');
    }
    if (!formData.currentImpact.trim()) {
      newErrors.push('Current Impact is required');
    }
    if (!formData.actionsUnderway.trim()) {
      newErrors.push('Actions Underway is required');
    }
    if (!formData.nextSteps.trim()) {
      newErrors.push('Next Steps is required');
    }
    if (!formData.cxcStatus.trim()) {
      newErrors.push('CXC Status is required');
    }

    setErrors(newErrors);
    return newErrors.length === 0;
  };

  const generateOutput = () => {
    if (!validateForm()) {
      return;
    }

    // Helper function to add bullets to every line
    const addBulletsToLines = (text: string): string => {
      return text
        .split('\n')
        .map(line => line.trim())
        .filter(line => line.length > 0)
        .map(line => `• ${line}`)
        .join('\n');
    };

    let output = '';

    // Executive Summary Title - Always show header, with or without title
    if (formData.executiveSummaryTitle.trim()) {
      output += `Executive Summary: ${formData.executiveSummaryTitle}\n${'='.repeat(`Executive Summary: ${formData.executiveSummaryTitle}`.length)}\n\n`;
    } else {
      output += `Executive Summary\n${'='.repeat('Executive Summary'.length)}\n\n`;
    }

    // Current Status (required)
    output += `${addBulletsToLines(formData.currentStatus)}\n\n`;

    // Current Impact (required)
    output += `${addBulletsToLines(formData.currentImpact)}\n\n`;

    // Actions Underway (required)
    output += `${addBulletsToLines(formData.actionsUnderway)}\n\n`;

    // Next Steps (required)
    output += `${addBulletsToLines(formData.nextSteps)}\n\n`;

    // CXC Status (required)
    output += `CXC Status\n${'='.repeat('CXC Status'.length)}\n${addBulletsToLines(formData.cxcStatus)}\n\n`;

    // Next Update (optional)
    if (formData.nextUpdate.trim()) {
      output += `Next Update\n${'='.repeat('Next Update'.length)}\n${addBulletsToLines(formData.nextUpdate)}`;
    }

    setOutput(output.trim());
  };

  const copyToClipboard = async () => {
    try {
      await navigator.clipboard.writeText(output);
      setShowCopySuccess(true);
    } catch (err) {
      console.error('Failed to copy to clipboard:', err);
    }
  };

  const clearForm = () => {
    setFormData({
      executiveSummaryTitle: '',
      currentStatus: '',
      currentImpact: '',
      actionsUnderway: '',
      nextSteps: '',
      cxcStatus: '',
      nextUpdate: ''
    });
    setOutput('');
    setErrors([]);
  };

  const exportToFile = () => {
    const blob = new Blob([output], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `crisis-communication-${new Date().toISOString().split('T')[0]}.txt`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  };

  return (
    <ThemeProvider theme={theme}>
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Paper elevation={3} sx={{ p: 4 }}>
          <Typography variant="h4" component="h1" align="center" sx={{ mb: 3 }}>
            Crisis Communications Generator (Test Version)
          </Typography>

          {/* Error Messages */}
          {errors.length > 0 && (
            <Alert severity="error" sx={{ mb: 3 }}>
              <Typography variant="subtitle2" gutterBottom>
                Please fix the following errors:
              </Typography>
              <ul style={{ margin: 0, paddingLeft: '20px' }}>
                {errors.map((error, index) => (
                  <li key={index}>{error}</li>
                ))}
              </ul>
            </Alert>
          )}

          {/* Form Fields */}
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 3 }}>
            <TextField
              label="Executive Summary Title (Optional)"
              variant="outlined"
              fullWidth
              value={formData.executiveSummaryTitle}
              onChange={handleInputChange('executiveSummaryTitle')}
              placeholder={currentPlaceholders.executiveSummaryTitle}
              helperText="Optional: Brief title for the executive summary"
            />

            <TextField
              label="Current Status (Required)"
              variant="outlined"
              fullWidth
              required
              multiline
              rows={3}
              value={formData.currentStatus}
              onChange={handleInputChange('currentStatus')}
              placeholder={currentPlaceholders.currentStatus}
              error={errors.some(e => e.includes('Current Status'))}
            />

            <TextField
              label="Current Impact (Required)"
              variant="outlined"
              fullWidth
              required
              multiline
              rows={3}
              value={formData.currentImpact}
              onChange={handleInputChange('currentImpact')}
              placeholder={currentPlaceholders.currentImpact}
              error={errors.some(e => e.includes('Current Impact'))}
            />

            <TextField
              label="Actions Underway (Required)"
              variant="outlined"
              fullWidth
              required
              multiline
              rows={2}
              value={formData.actionsUnderway}
              onChange={handleInputChange('actionsUnderway')}
              placeholder={currentPlaceholders.actionsUnderway}
              error={errors.some(e => e.includes('Actions Underway'))}
            />

            <TextField
              label="Next Steps (Required)"
              variant="outlined"
              fullWidth
              required
              multiline
              rows={2}
              value={formData.nextSteps}
              onChange={handleInputChange('nextSteps')}
              placeholder={currentPlaceholders.nextSteps}
              error={errors.some(e => e.includes('Next Steps'))}
            />

            <TextField
              label="CXC Status (Required)"
              variant="outlined"
              fullWidth
              required
              multiline
              rows={2}
              value={formData.cxcStatus}
              onChange={handleInputChange('cxcStatus')}
              placeholder={currentPlaceholders.cxcStatus}
              error={errors.some(e => e.includes('CXC Status'))}
            />

            <TextField
              label="Next Update (Optional)"
              variant="outlined"
              fullWidth
              value={formData.nextUpdate}
              onChange={handleInputChange('nextUpdate')}
              placeholder={currentPlaceholders.nextUpdate}
            />
          </Box>

          {/* Action Buttons */}
          <Box sx={{ mt: 4, display: 'flex', gap: 2, justifyContent: 'center' }}>
            <Button
              variant="contained"
              size="large"
              onClick={generateOutput}
              sx={{ minWidth: 120 }}
            >
              Generate
            </Button>
            <Button
              variant="outlined"
              size="large"
              onClick={clearForm}
              sx={{ minWidth: 120 }}
            >
              Clear
            </Button>
          </Box>

          {/* Generated Output */}
          {output && (
            <>
              <Divider sx={{ my: 4 }} />
              <Box>
                <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                  <Typography variant="h6" sx={{ flexGrow: 1 }}>
                    Generated Communication
                  </Typography>
                  <IconButton
                    onClick={copyToClipboard}
                    size="small"
                    sx={{ ml: 1 }}
                    title="Copy to clipboard"
                  >
                    <ContentCopy />
                  </IconButton>
                  <IconButton
                    onClick={exportToFile}
                    size="small"
                    sx={{ ml: 1 }}
                    title="Export to file"
                  >
                    <Download />
                  </IconButton>
                </Box>
                <Paper
                  elevation={1}
                  sx={{
                    p: 3,
                    backgroundColor: '#f5f5f5',
                    fontFamily: 'monospace',
                    whiteSpace: 'pre-line',
                    wordBreak: 'break-word'
                  }}
                >
                  {output}
                </Paper>
              </Box>
            </>
          )}
        </Paper>

        {/* Copy Success Snackbar */}
        <Snackbar
          open={showCopySuccess}
          autoHideDuration={3000}
          onClose={() => setShowCopySuccess(false)}
          message="Copied to clipboard!"
        />
      </Container>
    </ThemeProvider>
  );
}

export default SimpleApp;
