import React, { useState, useEffect } from 'react';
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
  Accordion,
  AccordionSummary,
  AccordionDetails,
  Chip,
  CircularProgress,
} from '@mui/material';
import { ContentCopy, Download, GetApp, AutoFixHigh, ExpandMore, Psychology } from '@mui/icons-material';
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

interface OutputAISuggestion {
  section: string;
  originalText: string;
  suggestedText: string;
  reasoning: string;
}

interface OutputAIState {
  isAnalyzing: boolean;
  suggestions: OutputAISuggestion[];
  showSuggestions: boolean;
}

function App() {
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
  const [deferredPrompt, setDeferredPrompt] = useState<any>(null);
  const [showInstallButton, setShowInstallButton] = useState(false);
  const [aiAnalysis, setAiAnalysis] = useState<OutputAIState>({
    isAnalyzing: false,
    suggestions: [],
    showSuggestions: false
  });

  // PWA Install handling
  useEffect(() => {
    const handleBeforeInstallPrompt = (e: Event) => {
      e.preventDefault();
      setDeferredPrompt(e);
      setShowInstallButton(true);
    };

    window.addEventListener('beforeinstallprompt', handleBeforeInstallPrompt);

    return () => {
      window.removeEventListener('beforeinstallprompt', handleBeforeInstallPrompt);
    };
  }, []);

  // Load saved data from localStorage on component mount - DISABLED for fresh start
  useEffect(() => {
    // Comment out auto-restore functionality to always start fresh
    // const savedData = localStorage.getItem('crisisCommLastSubmission');
    // if (savedData) {
    //   try {
    //     const parsed = JSON.parse(savedData);
    //     if (parsed.formData) {
    //       setFormData(parsed.formData);
    //     }
    //   } catch (error) {
    //     console.error('Error loading saved data:', error);
    //   }
    // }
  }, []);

  const currentPlaceholders = normalCommPlaceholders;

  // Create stable handler using the same pattern as SimpleApp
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

    // Save to local storage
    saveToLocalStorage();
  };

  // Save data to localStorage whenever form is submitted
  const saveToLocalStorage = () => {
    const dataToSave = {
      formData,
      timestamp: new Date().toISOString()
    };
    localStorage.setItem('crisisCommLastSubmission', JSON.stringify(dataToSave));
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
    localStorage.removeItem('lastSubmission'); // Clear local storage on form clear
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

  const handleInstallClick = async () => {
    if (deferredPrompt) {
      deferredPrompt.prompt();
      const { outcome } = await deferredPrompt.userChoice;
      if (outcome === 'accepted') {
        setDeferredPrompt(null);
        setShowInstallButton(false);
      }
    }
  };

  // AI Output Analysis Functions
  const analyzeGeneratedOutput = async () => {
    if (!output.trim()) {
      alert('No output to analyze. Please generate some content first.');
      return;
    }

    setAiAnalysis({ isAnalyzing: true, suggestions: [], showSuggestions: false });

    try {
      // Simulate AI analysis delay
      await new Promise(resolve => setTimeout(resolve, 2000));

      // Parse the output into sections and analyze each bullet point
      const suggestions = await generateOutputSuggestions(output);
      
      setAiAnalysis({
        isAnalyzing: false,
        suggestions: suggestions,
        showSuggestions: true
      });
    } catch (error) {
      console.error('AI analysis failed:', error);
      setAiAnalysis({ isAnalyzing: false, suggestions: [], showSuggestions: false });
      alert('AI analysis failed. Please try again.');
    }
  };

  const generateOutputSuggestions = async (text: string): Promise<OutputAISuggestion[]> => {
    const suggestions: OutputAISuggestion[] = [];
    const lines = text.split('\n').filter(line => line.trim().length > 0);
    
    let currentSection = '';
    
    for (const line of lines) {
      // Detect section headers (lines with = underneath or standalone headers)
      if (line.includes('=') || (!line.startsWith('•') && line.trim().length > 0 && !line.includes('•'))) {
        if (!line.includes('=')) {
          currentSection = line.trim();
        }
        continue;
      }
      
      // Process bullet points
      if (line.startsWith('•')) {
        const originalBullet = line.trim();
        const bulletText = originalBullet.substring(1).trim(); // Remove bullet
        
        if (bulletText.length > 10) { // Only analyze substantial bullets
          const improved = await improveBulletPoint(bulletText, currentSection);
          if (improved.suggestedText !== bulletText) {
            suggestions.push({
              section: currentSection || 'General',
              originalText: originalBullet,
              suggestedText: '• ' + improved.suggestedText,
              reasoning: improved.reasoning
            });
          }
        }
      }
    }
    
    return suggestions;
  };

  const improveBulletPoint = async (text: string, section: string): Promise<{suggestedText: string, reasoning: string}> => {
    // Enhanced AI improvement logic focused on professional tone and conciseness
    let suggestion = text.trim();
    let reasoning = '';

    // Remove redundant words and phrases
    suggestion = suggestion
      .replace(/\bat this time\b/gi, '')
      .replace(/\bcurrently at this point\b/gi, 'currently')
      .replace(/\bin order to\b/gi, 'to')
      .replace(/\bdue to the fact that\b/gi, 'because')
      .replace(/\bfor the purpose of\b/gi, 'to')
      .replace(/\bat the present time\b/gi, 'currently')
      .replace(/\bplease be advised that\b/gi, '')
      .replace(/\bit should be noted that\b/gi, '')
      .replace(/\bwe would like to inform you that\b/gi, '')
      .replace(/\bassist with\b/gi, 'resolve')
      .replace(/\btake action\b/gi, 'act')
      .replace(/\bmake an attempt\b/gi, 'attempt')
      .replace(/\bprovide assistance\b/gi, 'assist');

    // Apply section-specific professional improvements
    if (section.toLowerCase().includes('status') || section.toLowerCase().includes('current')) {
      suggestion = suggestion
        .replace(/\bour system is down\b/gi, 'System experiencing outage')
        .replace(/\bthe system is not working\b/gi, 'System non-operational')
        .replace(/\bwe're having issues with\b/gi, 'Experiencing disruption to')
        .replace(/\bthere are problems with\b/gi, 'Service degradation affecting')
        .replace(/\bsomething is wrong with\b/gi, 'Issue identified with')
        .replace(/\bis broken\b/gi, 'is non-functional')
        .replace(/\bisn't working\b/gi, 'is inoperative')
        .replace(/\bhas stopped working\b/gi, 'is offline')
        .replace(/\bwe are working on\b/gi, 'Teams addressing')
        .replace(/\btrying to fix\b/gi, 'implementing resolution for')
        .replace(/\blooking into\b/gi, 'investigating')
        .replace(/\bfiguring out\b/gi, 'determining root cause of');
      reasoning = 'Converted to concise, professional status language';
      
    } else if (section.toLowerCase().includes('impact')) {
      suggestion = suggestion
        .replace(/\bcustomers are not able to\b/gi, 'Users unable to')
        .replace(/\bpeople can't\b/gi, 'Users cannot')
        .replace(/\bno one can\b/gi, 'Access unavailable to')
        .replace(/\bthis means that\b/gi, 'Result:')
        .replace(/\bas a result of this\b/gi, 'Consequently,')
        .replace(/\bthis is causing\b/gi, 'Impact:')
        .replace(/\bmight not be able to\b/gi, 'may experience difficulty')
        .replace(/\bcould have trouble\b/gi, 'may encounter issues')
        .replace(/\bwill probably\b/gi, 'will likely')
        .replace(/\bthere is no impact\b/gi, 'Minimal operational impact')
        .replace(/\beverything is working fine\b/gi, 'All systems operational');
      reasoning = 'Transformed to crisp impact statements';
      
    } else if (section.toLowerCase().includes('action') || section.toLowerCase().includes('underway')) {
      suggestion = suggestion
        .replace(/\bwe are currently working on\b/gi, 'Engineering implementing')
        .replace(/\bour team is trying to\b/gi, 'Team executing')
        .replace(/\bwe're attempting to\b/gi, 'Initiating')
        .replace(/\bour engineers are looking at\b/gi, 'Engineers analyzing')
        .replace(/\bwe have started to\b/gi, 'Commenced')
        .replace(/\bwe are in the process of\b/gi, 'Executing')
        .replace(/\bour technicians are working to\b/gi, 'Technical teams deploying')
        .replace(/\bwe're doing everything we can to\b/gi, 'Prioritizing')
        .replace(/\brestarting the system\b/gi, 'system restart')
        .replace(/\bfixing the problem\b/gi, 'implementing solution')
        .replace(/\btesting to make sure\b/gi, 'validating')
        .replace(/\bchecking if\b/gi, 'verifying');
      reasoning = 'Condensed to action-focused executive language';
      
    } else if (section.toLowerCase().includes('next') || section.toLowerCase().includes('steps')) {
      suggestion = suggestion
        .replace(/\bwe plan to\b/gi, 'Will')
        .replace(/\bwe are going to\b/gi, 'Will')
        .replace(/\bour next step will be to\b/gi, 'Next:')
        .replace(/\bafter that we will\b/gi, 'Subsequently will')
        .replace(/\bonce we complete\b/gi, 'Upon completion,')
        .replace(/\bwe intend to\b/gi, 'Will')
        .replace(/\bthe plan is to\b/gi, 'Plan:')
        .replace(/\bwe will continue to\b/gi, 'Will maintain')
        .replace(/\bkeep monitoring\b/gi, 'monitor continuously')
        .replace(/\bwatch closely\b/gi, 'monitor')
        .replace(/\bmake sure everything is working\b/gi, 'validate functionality')
        .replace(/\bcheck that all systems are okay\b/gi, 'confirm system stability');
      reasoning = 'Streamlined to directive next steps format';
      
    } else if (section.toLowerCase().includes('cxc')) {
      suggestion = suggestion
        .replace(/\bthe customer experience center\b/gi, 'CXC')
        .replace(/\bis operating normally\b/gi, 'operational')
        .replace(/\bis functioning as expected\b/gi, 'performing nominally')
        .replace(/\bremains fully functional\b/gi, 'maintains full operation')
        .replace(/\blong term plan\b/gi, 'long-term strategy')
        .replace(/\bpermanent fix\b/gi, 'permanent resolution')
        .replace(/\bgoing forward\b/gi, 'subsequent to')
        .replace(/\bin the future\b/gi, 'prospectively');
      reasoning = 'Refined for executive technical communication';
    }

    // Universal professional and conciseness improvements
    suggestion = suggestion
      .replace(/\bvery\b/gi, '')
      .replace(/\breally\b/gi, '')
      .replace(/\bquite\b/gi, '')
      .replace(/\bactually\b/gi, '')
      .replace(/\bobviously\b/gi, '')
      .replace(/\bclearly\b/gi, '')
      .replace(/\bbasically\b/gi, '')
      .replace(/\bessentially\b/gi, '')
      .replace(/\bfundamentally\b/gi, '')
      .replace(/\bat this moment in time\b/gi, 'currently')
      .replace(/\bprevious to\b/gi, 'before')
      .replace(/\bsubsequent to\b/gi, 'after')
      .replace(/\bprior to\b/gi, 'before')
      .replace(/\bin the event that\b/gi, 'if')
      .replace(/\bin the case of\b/gi, 'if')
      .replace(/\bwith regard to\b/gi, 'regarding')
      .replace(/\bin reference to\b/gi, 'regarding')
      .replace(/\bconcerning the matter of\b/gi, 'regarding')
      .replace(/\ba number of\b/gi, 'several')
      .replace(/\ba large number of\b/gi, 'many')
      .replace(/\ba small number of\b/gi, 'few')
      .replace(/\bit is important to note\b/gi, '')
      .replace(/\bplease note that\b/gi, '')
      .replace(/\bwe want to let you know\b/gi, '')
      .replace(/\bwe would like to update you\b/gi, '')
      .replace(/\bkindly be informed\b/gi, '');

    // Convert passive voice to active where possible
    suggestion = suggestion
      .replace(/\bis being investigated by\b/gi, 'under investigation by')
      .replace(/\bwill be resolved by\b/gi, 'resolution by')
      .replace(/\bhas been identified by\b/gi, 'identified by')
      .replace(/\bis being worked on\b/gi, 'in progress')
      .replace(/\bwill be implemented\b/gi, 'implementation scheduled')
      .replace(/\bis being tested\b/gi, 'under testing')
      .replace(/\bwill be monitored\b/gi, 'monitoring initiated');

    // Make numbers and times more professional
    suggestion = suggestion
      .replace(/\ba few minutes\b/gi, '5-10 minutes')
      .replace(/\bsome time\b/gi, 'estimated timeframe')
      .replace(/\ba while\b/gi, 'duration pending')
      .replace(/\bsoon\b/gi, 'shortly')
      .replace(/\bASAP\b/gi, 'immediately')
      .replace(/\basap\b/gi, 'immediately');

    // Clean up formatting and whitespace
    suggestion = suggestion
      .replace(/\s+/g, ' ')  // Multiple spaces to single space
      .replace(/\s*,\s*/g, ', ')  // Proper comma spacing
      .replace(/\s*\.\s*/g, '. ')  // Proper period spacing
      .replace(/^\s+|\s+$/g, '')  // Trim
      .replace(/^(.)/g, (match) => match.toUpperCase()); // Capitalize first letter

    // Ensure proper punctuation
    if (suggestion && !suggestion.match(/[.!?:]$/)) {
      suggestion += '.';
    }

    // Only return suggestion if it's meaningfully different (not just punctuation)
    const originalCleaned = text.replace(/[^\w\s]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
    const suggestionCleaned = suggestion.replace(/[^\w\s]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
    
    if (originalCleaned === suggestionCleaned) {
      return {
        suggestedText: text,
        reasoning: 'Text is already appropriately professional and concise'
      };
    }

    // Calculate improvement metrics
    const originalWordCount = text.split(/\s+/).length;
    const newWordCount = suggestion.split(/\s+/).length;
    const reduction = originalWordCount - newWordCount;
    
    if (reduction > 0) {
      reasoning += ` Reduced by ${reduction} word${reduction === 1 ? '' : 's'} while maintaining clarity.`;
    }

    return {
      suggestedText: suggestion,
      reasoning: reasoning || 'Enhanced for professional tone and conciseness'
    };
  };

  const applySuggestion = (index: number) => {
    const suggestion = aiAnalysis.suggestions[index];
    if (suggestion) {
      const newOutput = output.replace(suggestion.originalText, suggestion.suggestedText);
      setOutput(newOutput);
      
      // Remove the applied suggestion from the list
      const newSuggestions = aiAnalysis.suggestions.filter((_, i) => i !== index);
      setAiAnalysis(prev => ({
        ...prev,
        suggestions: newSuggestions
      }));
    }
  };

  const dismissSuggestion = (index: number) => {
    const newSuggestions = aiAnalysis.suggestions.filter((_, i) => i !== index);
    setAiAnalysis(prev => ({
      ...prev,
      suggestions: newSuggestions
    }));
  };

  const dismissAllSuggestions = () => {
    setAiAnalysis(prev => ({
      ...prev,
      showSuggestions: false,
      suggestions: []
    }));
  };

  return (
    <ThemeProvider theme={theme}>
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Paper elevation={3} sx={{ p: 4 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', mb: 3 }}>
            <Typography variant="h4" component="h1" align="center" sx={{ flexGrow: 1 }}>
              Crisis Communications Generator
            </Typography>
            {showInstallButton && (
              <IconButton
                onClick={handleInstallClick}
                size="large"
                color="primary"
                title="Install App"
                sx={{ ml: 2 }}
              >
                <GetApp />
              </IconButton>
            )}
          </Box>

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
              helperText="Required: Describe the current status"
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
              helperText="Required: Describe the current impact"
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
              helperText="Required: Actions currently being taken"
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
              helperText="Required: Immediate next steps"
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
              helperText="Required: Status of the CXC"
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
                    onClick={analyzeGeneratedOutput}
                    disabled={aiAnalysis.isAnalyzing}
                    size="small"
                    sx={{ 
                      ml: 1,
                      color: aiAnalysis.isAnalyzing ? 'action.disabled' : 'primary.main',
                      bgcolor: 'background.paper',
                      border: '1px solid',
                      borderColor: 'primary.main',
                      '&:hover': { 
                        backgroundColor: 'primary.main', 
                        color: 'white',
                        borderColor: 'primary.dark'
                      },
                      '&:disabled': {
                        bgcolor: 'action.disabledBackground',
                        borderColor: 'action.disabled'
                      }
                    }}
                    title="Analyze with AI for suggestions"
                  >
                    {aiAnalysis.isAnalyzing ? (
                      <CircularProgress size={20} />
                    ) : (
                      <AutoFixHigh />
                    )}
                  </IconButton>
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
                
                {/* AI Suggestions */}
                {aiAnalysis.showSuggestions && aiAnalysis.suggestions.length > 0 && (
                  <Box sx={{ mt: 3 }}>
                    <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                      <Psychology sx={{ mr: 1, color: 'primary.main' }} />
                      <Typography variant="h6" sx={{ flexGrow: 1 }}>
                        AI Suggestions ({aiAnalysis.suggestions.length})
                      </Typography>
                      <Button
                        size="small"
                        onClick={dismissAllSuggestions}
                        sx={{ ml: 1 }}
                      >
                        Dismiss All
                      </Button>
                    </Box>
                    {aiAnalysis.suggestions.map((suggestion, index) => (
                      <Accordion key={index} sx={{ mb: 1 }}>
                        <AccordionSummary expandIcon={<ExpandMore />}>
                          <Box sx={{ display: 'flex', alignItems: 'center', width: '100%' }}>
                            <Chip 
                              label={suggestion.section} 
                              size="small" 
                              sx={{ mr: 2 }}
                              color="primary"
                              variant="outlined"
                            />
                            <Typography variant="body2" sx={{ flexGrow: 1, color: 'text.secondary' }}>
                              {suggestion.originalText.substring(0, 60)}...
                            </Typography>
                          </Box>
                        </AccordionSummary>
                        <AccordionDetails>
                          <Box>
                            <Typography variant="subtitle2" gutterBottom>
                              Current:
                            </Typography>
                            <Paper sx={{ p: 2, mb: 2, backgroundColor: '#ffebee' }}>
                              <Typography variant="body2" sx={{ fontFamily: 'monospace' }}>
                                {suggestion.originalText}
                              </Typography>
                            </Paper>
                            
                            <Typography variant="subtitle2" gutterBottom>
                              Suggested:
                            </Typography>
                            <Paper sx={{ p: 2, mb: 2, backgroundColor: '#e8f5e8' }}>
                              <Typography variant="body2" sx={{ fontFamily: 'monospace' }}>
                                {suggestion.suggestedText}
                              </Typography>
                            </Paper>
                            
                            <Typography variant="body2" sx={{ fontStyle: 'italic', mb: 2, color: 'text.secondary' }}>
                              {suggestion.reasoning}
                            </Typography>
                            
                            <Box sx={{ display: 'flex', gap: 1 }}>
                              <Button
                                variant="contained"
                                size="small"
                                onClick={() => applySuggestion(index)}
                                sx={{ backgroundColor: 'success.main' }}
                              >
                                Apply Suggestion
                              </Button>
                              <Button
                                variant="outlined"
                                size="small"
                                onClick={() => dismissSuggestion(index)}
                              >
                                Dismiss
                              </Button>
                            </Box>
                          </Box>
                        </AccordionDetails>
                      </Accordion>
                    ))}
                  </Box>
                )}
              </Box>
            </>
          )}

          {/* Install Button */}
          {showInstallButton && (
            <Box sx={{ mt: 4, textAlign: 'center' }}>
              <Button
                variant="contained"
                onClick={handleInstallClick}
                size="large"
                sx={{ minWidth: 120 }}
              >
                Install App
              </Button>
            </Box>
          )}

          {/* AI Analysis Section */}
          {output && (
            <>
              <Divider sx={{ my: 4 }} />
              <Box>
                <Typography variant="h6" gutterBottom>
                  AI Analysis and Suggestions
                </Typography>
                <Button
                  variant="outlined"
                  size="small"
                  onClick={analyzeGeneratedOutput}
                  disabled={aiAnalysis.isAnalyzing}
                  sx={{ mb: 2 }}
                >
                  {aiAnalysis.isAnalyzing ? <CircularProgress size={24} /> : 'Analyze Output'}
                </Button>
                
                {/* Suggestions Accordion */}
                {aiAnalysis.showSuggestions && aiAnalysis.suggestions.length > 0 && (
                  <Accordion>
                    <AccordionSummary expandIcon={<ExpandMore />}>
                      <Typography variant="subtitle1">
                        {aiAnalysis.suggestions.length} Suggestion(s) Available
                      </Typography>
                    </AccordionSummary>
                    <AccordionDetails>
                      <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                        {aiAnalysis.suggestions.map((suggestion, index) => (
                          <Paper key={index} elevation={1} sx={{ p: 2 }}>
                            <Typography variant="body2" gutterBottom>
                              <strong>Section:</strong> {suggestion.section}
                            </Typography>
                            <Typography variant="body2" gutterBottom>
                              <strong>Original:</strong> {suggestion.originalText}
                            </Typography>
                            <Typography variant="body2" gutterBottom>
                              <strong>Suggested:</strong> {suggestion.suggestedText}
                            </Typography>
                            <Typography variant="body2" color="text.secondary" gutterBottom>
                              <strong>Reasoning:</strong> {suggestion.reasoning}
                            </Typography>
                            <Box sx={{ display: 'flex', gap: 1, mt: 1 }}>
                              <Button
                                variant="contained"
                                size="small"
                                onClick={() => applySuggestion(index)}
                                sx={{ flexGrow: 1 }}
                              >
                                Apply Suggestion
                              </Button>
                              <Button
                                variant="outlined"
                                size="small"
                                onClick={() => dismissSuggestion(index)}
                                sx={{ flexGrow: 1 }}
                              >
                                Dismiss
                              </Button>
                            </Box>
                          </Paper>
                        ))}
                      </Box>
                    </AccordionDetails>
                  </Accordion>
                )}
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

export default App;
