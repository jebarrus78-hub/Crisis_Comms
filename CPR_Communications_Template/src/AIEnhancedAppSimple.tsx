import React, { useState } from 'react';
import axios from 'axios';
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
  Card,
  CardContent,
  Tab,
  Tabs,
  Badge,
  LinearProgress,
  Tooltip,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Switch,
  FormControlLabel,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Checkbox,
} from '@mui/material';
import {
  ContentCopy,
  Download,
  GetApp,
  AutoFixHigh,
  ExpandMore,
  Psychology,
  TrendingUp,
  Assessment,
  Security,
  Group,
  Language,
  Lightbulb,
  CheckCircle,
  Warning,
  Error,
  Speed,
  SmartToy,
} from '@mui/icons-material';
import './App.css';

const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
    success: {
      main: '#2e7d32',
    },
    warning: {
      main: '#ed6c02',
    },
    error: {
      main: '#d32f2f',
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

// API Configuration
const AI_API_BASE = 'http://localhost:5001';

interface FormData {
  executiveSummaryTitle: string;
  currentStatus: string;
  currentImpact: string;
  actionsUnderway: string;
  nextSteps: string;
  cxcStatus: string;
  nextUpdate: string;
}

interface AIAnalysisResult {
  sentiment_analysis: {
    overall_sentiment: string;
    confidence_score: number;
    emotional_tone: string;
    urgency_level: string;
  };
  readability_metrics: {
    flesch_reading_ease: number;
    flesch_kincaid_grade: number;
    automated_readability_index: number;
    reading_level: string;
  };
  compliance_check: {
    overall_score: number;
    issues: string[];
    recommendations: string[];
  };
  stakeholder_analysis: {
    primary_audience: string[];
    communication_tone: string;
    key_concerns: string[];
  };
  enhancement_suggestions: Array<{
    section: string;
    current_text: string;
    suggested_improvement: string;
    reasoning: string;
    priority: string;
  }>;
  crisis_metrics: {
    severity_score: number;
    urgency_score: number;
    impact_assessment: string;
    recommended_timeline: string;
  };
  multi_version_suggestions: {
    executive_summary: string;
    technical_details: string;
    public_statement: string;
    internal_memo: string;
  };
}

interface TabPanelProps {
  children?: React.ReactNode;
  index: number;
  value: number;
}

function TabPanel(props: TabPanelProps) {
  const { children, value, index, ...other } = props;

  return (
    <div
      role="tabpanel"
      hidden={value !== index}
      id={`simple-tabpanel-${index}`}
      aria-labelledby={`simple-tab-${index}`}
      {...other}
    >
      {value === index && (
        <Box sx={{ p: 3 }}>
          {children}
        </Box>
      )}
    </div>
  );
}

const normalCommPlaceholders = {
  executiveSummaryTitle: "Increased Volcano Activity near MXC - Informational",
  currentStatus: "Popocatepetl Volcano is on Phase-3 Yellow alert (Medium), and moderated ash rain and explosion activity were observed in a 7.5-mile radius.",
  currentImpact: "RCDN5 is fully powered for both AC and DC. CXC Lab teams and COE (Center of Excellence) have successfully powered on all equipment and are functioning normally.",
  actionsUnderway: "Managers advised to reach out, monitoring ongoing.",
  nextSteps: "TAC BFT is meeting to discuss the response plan. Further communication will be sent once the discussion is completed:",
  cxcStatus: "The long-term solution will be implemented before June 2024, next steps will be communicated before the next maintenance window.",
  nextUpdate: "Further communication will be sent if activity increases."
};

function AIEnhancedApp() {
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
  const [activeTab, setActiveTab] = useState(0);
  
  // AI Enhancement States
  const [aiAnalysis, setAiAnalysis] = useState<AIAnalysisResult | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [aiEnabled, setAiEnabled] = useState(true);
  const [autoAnalyze, setAutoAnalyze] = useState(false);
  const [analysisProgress, setAnalysisProgress] = useState(0);
  const [stakeholderMode, setStakeholderMode] = useState('executive');
  const [selectedStakeholderTypes, setSelectedStakeholderTypes] = useState<string[]>(['executive', 'technical', 'public', 'internal']);
  const [multiStakeholderOutputs, setMultiStakeholderOutputs] = useState<{[key: string]: string}>({});
  const [isGeneratingMultiStakeholder, setIsGeneratingMultiStakeholder] = useState(false);

  // Handle input changes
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

      // Auto-analyze if enabled
      if (autoAnalyze && aiEnabled && event.target.value.length > 50) {
        debounceAnalysis();
      }
    };
  };

  // Debounced analysis for auto-analyze mode
  let analysisTimeout: NodeJS.Timeout;
  const debounceAnalysis = () => {
    clearTimeout(analysisTimeout);
    analysisTimeout = setTimeout(() => {
      performAIAnalysis();
    }, 2000);
  };

  // Perform AI Analysis
  const performAIAnalysis = async () => {
    if (!aiEnabled) return;
    
    setIsAnalyzing(true);
    setAnalysisProgress(0);
    
    try {
      const progressInterval = setInterval(() => {
        setAnalysisProgress(prev => Math.min(prev + 10, 90));
      }, 200);

      // Create text from form data for analysis
      const analysisText = `${formData.executiveSummaryTitle}

${formData.currentStatus}

${formData.currentImpact}

${formData.actionsUnderway}

${formData.nextSteps}

${formData.cxcStatus ? 'CXC Status: ' + formData.cxcStatus : ''}

${formData.nextUpdate ? 'Next Update: ' + formData.nextUpdate : ''}`.trim();

      const response = await axios.post(`${AI_API_BASE}/analyze`, {
        text: analysisText,
        context: {
          industry: 'general',
          crisis_level: 'medium',
          public_company: true,
          stakeholder_mode: stakeholderMode,
          analysis_level: 'comprehensive'
        }
      });
      
      clearInterval(progressInterval);
      setAnalysisProgress(100);
      
      setAiAnalysis(response.data);
      setActiveTab(1); // Switch to analysis tab
      
      setTimeout(() => setAnalysisProgress(0), 1000);
    } catch (error) {
      console.error('AI Analysis failed:', error);
      setErrors(['AI analysis failed. Please check if the Python backend is running.']);
    } finally {
      setIsAnalyzing(false);
    }
  };

  // Apply AI Suggestion
  const applySuggestion = (suggestion: any) => {
    const fieldMap: { [key: string]: keyof FormData } = {
      'Executive Summary Title': 'executiveSummaryTitle',
      'Current Status': 'currentStatus',
      'Current Impact': 'currentImpact',
      'Actions Underway': 'actionsUnderway',
      'Next Steps': 'nextSteps',
      'CXC Status': 'cxcStatus',
      'Next Update': 'nextUpdate'
    };

    const field = fieldMap[suggestion.section];
    if (field) {
      setFormData(prev => ({
        ...prev,
        [field]: suggestion.suggested_improvement
      }));
    }
  };

  // Generate multi-stakeholder output
  const generateMultiStakeholderOutput = async () => {
    if (!validateRequiredFields()) return;
    
    setIsGeneratingMultiStakeholder(true);
    
    try {
      const response = await axios.post(`${AI_API_BASE}/generate-multi-stakeholder`, {
        crisis_data: formData,
        stakeholder_types: selectedStakeholderTypes
      });
      
      // Store individual stakeholder outputs
      setMultiStakeholderOutputs(response.data.stakeholder_communications);
      
      // Also set the main output to the formatted combined output
      setOutput(response.data.formatted_output);
      setActiveTab(3); // Switch to multi-stakeholder tab
    } catch (error) {
      console.error('Multi-stakeholder generation failed:', error);
      setErrors(['Multi-stakeholder generation failed. Please check if the Python backend is running.']);
      // Fallback to standard generation
      generateStandardOutput();
    } finally {
      setIsGeneratingMultiStakeholder(false);
    }
  };

  // Handle stakeholder type selection
  const handleStakeholderTypeToggle = (stakeholderType: string) => {
    setSelectedStakeholderTypes(prev => {
      if (prev.includes(stakeholderType)) {
        return prev.filter(type => type !== stakeholderType);
      } else {
        return [...prev, stakeholderType];
      }
    });
  };

  // Validate required fields
  const validateRequiredFields = (): boolean => {
    const requiredFields: (keyof FormData)[] = [
      'executiveSummaryTitle',
      'currentStatus',
      'currentImpact',
      'actionsUnderway',
      'nextSteps'
    ];

    const newErrors: string[] = [];
    
    requiredFields.forEach(field => {
      if (!formData[field].trim()) {
        const fieldName = field.replace(/([A-Z])/g, ' $1').replace(/^./, str => str.toUpperCase());
        newErrors.push(`${fieldName} is required`);
      }
    });

    setErrors(newErrors);
    return newErrors.length === 0;
  };

  // Generate standard output
  const generateStandardOutput = () => {
    if (!validateRequiredFields()) return;

    // Start with Executive Summary title and underline
    let generatedOutput = `Executive Summary: ${formData.executiveSummaryTitle}\n`;
    generatedOutput += '='.repeat(`Executive Summary: ${formData.executiveSummaryTitle}`.length) + '\n\n';

    // Add bullet points for main content
    if (formData.currentStatus.trim()) {
      generatedOutput += `• ${formData.currentStatus}\n\n`;
    }
    
    if (formData.currentImpact.trim()) {
      generatedOutput += `• ${formData.currentImpact}\n\n`;
    }
    
    if (formData.actionsUnderway.trim()) {
      generatedOutput += `• ${formData.actionsUnderway}\n\n`;
    }
    
    if (formData.nextSteps.trim()) {
      generatedOutput += `• ${formData.nextSteps}\n\n`;
    }

    // Add CXC Status section if provided
    if (formData.cxcStatus.trim()) {
      generatedOutput += 'CXC Status\n';
      generatedOutput += '==========\n';
      generatedOutput += `• ${formData.cxcStatus}\n\n`;
    }

    // Add Next Update section if provided
    if (formData.nextUpdate.trim()) {
      generatedOutput += 'Next Update\n';
      generatedOutput += '===========\n';
      generatedOutput += `• ${formData.nextUpdate}`;
    }

    setOutput(generatedOutput);
    setActiveTab(2); // Switch to output tab
  };

  // Copy to clipboard
  const copyToClipboard = async () => {
    try {
      await navigator.clipboard.writeText(output);
      setShowCopySuccess(true);
    } catch (err) {
      console.error('Failed to copy text: ', err);
    }
  };

  // Download as file
  const downloadAsFile = () => {
    const element = document.createElement('a');
    const file = new Blob([output], { type: 'text/plain' });
    element.href = URL.createObjectURL(file);
    element.download = `crisis-communication-${new Date().getTime()}.txt`;
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  // Load placeholder data
  const loadPlaceholderData = () => {
    setFormData(normalCommPlaceholders);
    if (autoAnalyze && aiEnabled) {
      setTimeout(performAIAnalysis, 1000);
    }
  };

  // Clear all data
  const clearData = () => {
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
    setAiAnalysis(null);
    setErrors([]);
  };

  // Render severity indicator
  const renderSeverityIndicator = (score: number) => {
    const severity = score > 7 ? 'high' : score > 4 ? 'medium' : 'low';
    const color = severity === 'high' ? 'error' : severity === 'medium' ? 'warning' : 'success';
    return (
      <Chip 
        label={`${severity.toUpperCase()} (${score}/10)`} 
        color={color} 
        size="small" 
        icon={severity === 'high' ? <Error /> : severity === 'medium' ? <Warning /> : <CheckCircle />}
      />
    );
  };

  return (
    <ThemeProvider theme={theme}>
      <Container maxWidth="xl" sx={{ py: 4 }}>
        <Paper elevation={3} sx={{ p: 4, mb: 4 }}>
          <Box display="flex" alignItems="center" justifyContent="space-between" mb={3}>
            <Box display="flex" alignItems="center" gap={2}>
              <SmartToy color="primary" fontSize="large" />
              <Typography variant="h4" component="h1">
                ✅ Crisis Communications Generator (AI Fixed)
              </Typography>
              <Badge badgeContent="ADVANCED" color="secondary" />
            </Box>
            
            <Box display="flex" alignItems="center" gap={2}>
              <FormControlLabel
                control={
                  <Switch
                    checked={aiEnabled}
                    onChange={(e) => setAiEnabled(e.target.checked)}
                    color="primary"
                  />
                }
                label="AI Analysis"
              />
              
              <FormControlLabel
                control={
                  <Switch
                    checked={autoAnalyze}
                    onChange={(e) => setAutoAnalyze(e.target.checked)}
                    disabled={!aiEnabled}
                    color="secondary"
                  />
                }
                label="Auto-Analyze"
              />
            </Box>
          </Box>

          {isAnalyzing && (
            <Box sx={{ mb: 2 }}>
              <Typography variant="body2" gutterBottom>
                AI Analysis in Progress...
              </Typography>
              <LinearProgress variant="determinate" value={analysisProgress} />
            </Box>
          )}

          <Tabs value={activeTab} onChange={(_, newValue) => setActiveTab(newValue)} sx={{ mb: 3 }}>
            <Tab label="Communication Form" icon={<Group />} />
            <Tab 
              label={
                <Badge badgeContent={aiAnalysis ? '!' : 0} color="secondary">
                  AI Analysis
                </Badge>
              } 
              icon={<Psychology />} 
              disabled={!aiAnalysis}
            />
            <Tab label="Output & Export" icon={<GetApp />} disabled={!output} />
            <Tab label="Multi-Stakeholder" icon={<Language />} disabled={!aiEnabled} />
          </Tabs>

          <TabPanel value={activeTab} index={0}>
            {/* Form Content */}
            <Box display="flex" gap={3}>
              <Box flex={2}>
                {errors.length > 0 && (
                  <Alert severity="error" sx={{ mb: 2 }}>
                    <Typography variant="subtitle2">Please fix the following errors:</Typography>
                    <ul style={{ margin: '0.5rem 0 0 1rem' }}>
                      {errors.map((error, index) => (
                        <li key={index}>{error}</li>
                      ))}
                    </ul>
                  </Alert>
                )}

                <TextField
                  fullWidth
                  label="Executive Summary Title *"
                  placeholder={normalCommPlaceholders.executiveSummaryTitle}
                  value={formData.executiveSummaryTitle}
                  onChange={handleInputChange('executiveSummaryTitle')}
                  margin="normal"
                  error={errors.some(error => error.includes('Executive Summary Title'))}
                />

                <TextField
                  fullWidth
                  multiline
                  rows={3}
                  label="Current Status *"
                  placeholder={normalCommPlaceholders.currentStatus}
                  value={formData.currentStatus}
                  onChange={handleInputChange('currentStatus')}
                  margin="normal"
                  error={errors.some(error => error.includes('Current Status'))}
                />

                <TextField
                  fullWidth
                  multiline
                  rows={3}
                  label="Current Impact *"
                  placeholder={normalCommPlaceholders.currentImpact}
                  value={formData.currentImpact}
                  onChange={handleInputChange('currentImpact')}
                  margin="normal"
                  error={errors.some(error => error.includes('Current Impact'))}
                />

                <TextField
                  fullWidth
                  multiline
                  rows={3}
                  label="Actions Underway *"
                  placeholder={normalCommPlaceholders.actionsUnderway}
                  value={formData.actionsUnderway}
                  onChange={handleInputChange('actionsUnderway')}
                  margin="normal"
                  error={errors.some(error => error.includes('Actions Underway'))}
                />

                <TextField
                  fullWidth
                  multiline
                  rows={3}
                  label="Next Steps *"
                  placeholder={normalCommPlaceholders.nextSteps}
                  value={formData.nextSteps}
                  onChange={handleInputChange('nextSteps')}
                  margin="normal"
                  error={errors.some(error => error.includes('Next Steps'))}
                />

                <TextField
                  fullWidth
                  multiline
                  rows={2}
                  label="CXC Status (Optional)"
                  placeholder={normalCommPlaceholders.cxcStatus}
                  value={formData.cxcStatus}
                  onChange={handleInputChange('cxcStatus')}
                  margin="normal"
                />

                <TextField
                  fullWidth
                  multiline
                  rows={2}
                  label="Next Update (Optional)"
                  placeholder={normalCommPlaceholders.nextUpdate}
                  value={formData.nextUpdate}
                  onChange={handleInputChange('nextUpdate')}
                  margin="normal"
                />
              </Box>

              <Box flex={1}>
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Quick Actions
                    </Typography>
                    
                    <Box display="flex" flexDirection="column" gap={2}>
                      <Button
                        variant="contained"
                        startIcon={<AutoFixHigh />}
                        onClick={generateMultiStakeholderOutput}
                        disabled={!aiEnabled}
                        fullWidth
                      >
                        AI-Enhanced Generate
                      </Button>
                      
                      <Button
                        variant="outlined"
                        onClick={generateStandardOutput}
                        fullWidth
                      >
                        Standard Generate
                      </Button>
                      
                      <Button
                        variant="outlined"
                        startIcon={<Psychology />}
                        onClick={performAIAnalysis}
                        disabled={!aiEnabled || isAnalyzing}
                        fullWidth
                      >
                        {isAnalyzing ? 'Analyzing...' : 'AI Analysis'}
                      </Button>
                      
                      <Divider />
                      
                      <Button
                        variant="text"
                        onClick={loadPlaceholderData}
                        size="small"
                      >
                        Load Sample Data
                      </Button>
                      
                      <Button
                        variant="text"
                        onClick={clearData}
                        size="small"
                        color="secondary"
                      >
                        Clear All
                      </Button>
                    </Box>
                  </CardContent>
                </Card>

                {aiAnalysis && (
                  <Card sx={{ mt: 2 }}>
                    <CardContent>
                      <Typography variant="h6" gutterBottom>
                        <Assessment sx={{ mr: 1, verticalAlign: 'middle' }} />
                        Quick Metrics
                      </Typography>
                      
                      <Box display="flex" flexDirection="column" gap={1}>
                        <Box display="flex" justifyContent="space-between" alignItems="center">
                          <Typography variant="body2">Severity:</Typography>
                          {renderSeverityIndicator(aiAnalysis.crisis_metrics?.severity_score || 0)}
                        </Box>
                        
                        <Box display="flex" justifyContent="space-between" alignItems="center">
                          <Typography variant="body2">Sentiment:</Typography>
                          <Chip 
                            label={aiAnalysis.sentiment_analysis?.overall_sentiment || 'Unknown'} 
                            size="small"
                            color={
                              aiAnalysis.sentiment_analysis?.overall_sentiment === 'positive' ? 'success' :
                              aiAnalysis.sentiment_analysis?.overall_sentiment === 'negative' ? 'error' : 'default'
                            }
                          />
                        </Box>
                        
                        <Box display="flex" justifyContent="space-between" alignItems="center">
                          <Typography variant="body2">Readability:</Typography>
                          <Chip 
                            label={aiAnalysis.readability_metrics?.reading_level || 'Unknown'} 
                            size="small"
                            color="info"
                          />
                        </Box>
                      </Box>
                    </CardContent>
                  </Card>
                )}
              </Box>
            </Box>
          </TabPanel>

          <TabPanel value={activeTab} index={1}>
            {/* AI Analysis Results */}
            {aiAnalysis && (
              <Box display="flex" gap={3}>
                <Box flex={1}>
                  <Card>
                    <CardContent>
                      <Typography variant="h6" gutterBottom>
                        <TrendingUp sx={{ mr: 1, verticalAlign: 'middle' }} />
                        Sentiment Analysis
                      </Typography>
                      
                      <List>
                        <ListItem>
                          <ListItemIcon><Assessment /></ListItemIcon>
                          <ListItemText 
                            primary="Overall Sentiment" 
                            secondary={`${aiAnalysis.sentiment_analysis?.overall_sentiment} (${(aiAnalysis.sentiment_analysis?.confidence_score * 100).toFixed(1)}% confidence)`}
                          />
                        </ListItem>
                        <ListItem>
                          <ListItemIcon><Psychology /></ListItemIcon>
                          <ListItemText 
                            primary="Emotional Tone" 
                            secondary={aiAnalysis.sentiment_analysis?.emotional_tone}
                          />
                        </ListItem>
                        <ListItem>
                          <ListItemIcon><Speed /></ListItemIcon>
                          <ListItemText 
                            primary="Urgency Level" 
                            secondary={aiAnalysis.sentiment_analysis?.urgency_level}
                          />
                        </ListItem>
                      </List>
                    </CardContent>
                  </Card>
                </Box>

                <Box flex={1}>
                  <Card>
                    <CardContent>
                      <Typography variant="h6" gutterBottom>
                        <Security sx={{ mr: 1, verticalAlign: 'middle' }} />
                        Compliance Check
                      </Typography>
                      
                      <Box display="flex" alignItems="center" gap={2} mb={2}>
                        <Typography variant="body2">Overall Score:</Typography>
                        <LinearProgress 
                          variant="determinate" 
                          value={aiAnalysis.compliance_check?.overall_score || 0} 
                          sx={{ flexGrow: 1 }}
                        />
                        <Typography variant="body2">
                          {aiAnalysis.compliance_check?.overall_score || 0}%
                        </Typography>
                      </Box>
                      
                      {aiAnalysis.compliance_check?.issues && aiAnalysis.compliance_check.issues.length > 0 && (
                        <Box>
                          <Typography variant="subtitle2" color="error" gutterBottom>
                            Issues Found:
                          </Typography>
                          <ul>
                            {aiAnalysis.compliance_check.issues.map((issue, index) => (
                              <li key={index}>
                                <Typography variant="body2" color="error">{issue}</Typography>
                              </li>
                            ))}
                          </ul>
                        </Box>
                      )}
                    </CardContent>
                  </Card>
                </Box>
              </Box>
            )}

            {aiAnalysis?.enhancement_suggestions && (
              <Card sx={{ mt: 3 }}>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    <Lightbulb sx={{ mr: 1, verticalAlign: 'middle' }} />
                    Enhancement Suggestions
                  </Typography>
                  
                  {aiAnalysis.enhancement_suggestions.map((suggestion, index) => (
                    <Accordion key={index}>
                      <AccordionSummary expandIcon={<ExpandMore />}>
                        <Box display="flex" alignItems="center" gap={2} width="100%">
                          <Typography variant="subtitle1">{suggestion.section}</Typography>
                          <Chip 
                            label={suggestion.priority} 
                            size="small"
                            color={suggestion.priority === 'high' ? 'error' : suggestion.priority === 'medium' ? 'warning' : 'default'}
                          />
                        </Box>
                      </AccordionSummary>
                      <AccordionDetails>
                        <Box>
                          <Typography variant="body2" color="textSecondary" gutterBottom>
                            <strong>Current:</strong>
                          </Typography>
                          <Typography variant="body2" paragraph sx={{ bgcolor: 'grey.100', p: 1, borderRadius: 1 }}>
                            {suggestion.current_text}
                          </Typography>
                          
                          <Typography variant="body2" color="textSecondary" gutterBottom>
                            <strong>Suggested Improvement:</strong>
                          </Typography>
                          <Typography variant="body2" paragraph sx={{ bgcolor: 'success.50', p: 1, borderRadius: 1 }}>
                            {suggestion.suggested_improvement}
                          </Typography>
                          
                          <Typography variant="body2" color="textSecondary" gutterBottom>
                            <strong>Reasoning:</strong>
                          </Typography>
                          <Typography variant="body2" paragraph>
                            {suggestion.reasoning}
                          </Typography>
                          
                          <Button
                            variant="contained"
                            size="small"
                            startIcon={<CheckCircle />}
                            onClick={() => applySuggestion(suggestion)}
                          >
                            Apply Suggestion
                          </Button>
                        </Box>
                      </AccordionDetails>
                    </Accordion>
                  ))}
                </CardContent>
              </Card>
            )}
          </TabPanel>

          <TabPanel value={activeTab} index={2}>
            {/* Output and Export */}
            {output && (
              <Card>
                <CardContent>
                  <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                    <Typography variant="h6">Generated Communication</Typography>
                    <Box display="flex" gap={1}>
                      <Tooltip title="Copy to Clipboard">
                        <IconButton onClick={copyToClipboard}>
                          <ContentCopy />
                        </IconButton>
                      </Tooltip>
                      <Tooltip title="Download as File">
                        <IconButton onClick={downloadAsFile}>
                          <Download />
                        </IconButton>
                      </Tooltip>
                    </Box>
                  </Box>
                  
                  <Paper 
                    variant="outlined" 
                    sx={{ 
                      p: 2, 
                      bgcolor: 'grey.50', 
                      fontFamily: 'monospace',
                      whiteSpace: 'pre-wrap',
                      maxHeight: '400px',
                      overflow: 'auto'
                    }}
                  >
                    {output}
                  </Paper>
                </CardContent>
              </Card>
            )}
          </TabPanel>

          <TabPanel value={activeTab} index={3}>
            {/* Multi-Stakeholder Communications */}
            <Card>
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  <Group sx={{ mr: 1, verticalAlign: 'middle' }} />
                  Multi-Stakeholder Communication Generator
                </Typography>
                
                <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
                  Generate customized crisis communications for different stakeholder groups. 
                  Select which audiences you want to target and generate tailored messages for each.
                </Typography>

                {/* Stakeholder Type Selection */}
                <Box mb={3}>
                  <Typography variant="subtitle1" gutterBottom>
                    Select Stakeholder Types:
                  </Typography>
                  <Box display="flex" flexWrap="wrap" gap={1}>
                    {[
                      { key: 'executive', label: 'Executive Summary', description: 'Board-level communication' },
                      { key: 'technical', label: 'Technical Team', description: 'Engineering and IT teams' },
                      { key: 'public', label: 'Public Statement', description: 'Customers and media' },
                      { key: 'internal', label: 'Internal Memo', description: 'All employees' }
                    ].map((stakeholder) => (
                      <FormControlLabel
                        key={stakeholder.key}
                        control={
                          <Checkbox
                            checked={selectedStakeholderTypes.includes(stakeholder.key)}
                            onChange={() => handleStakeholderTypeToggle(stakeholder.key)}
                            color="primary"
                          />
                        }
                        label={
                          <Box>
                            <Typography variant="body2">{stakeholder.label}</Typography>
                            <Typography variant="caption" color="text.secondary">
                              {stakeholder.description}
                            </Typography>
                          </Box>
                        }
                      />
                    ))}
                  </Box>
                </Box>

                {/* Generate Button */}
                <Box mb={3}>
                  <Button
                    variant="contained"
                    color="primary"
                    onClick={generateMultiStakeholderOutput}
                    disabled={selectedStakeholderTypes.length === 0 || isGeneratingMultiStakeholder}
                    startIcon={isGeneratingMultiStakeholder ? <Assessment /> : <Language />}
                    size="large"
                  >
                    {isGeneratingMultiStakeholder 
                      ? 'Generating Communications...' 
                      : `Generate for ${selectedStakeholderTypes.length} Stakeholder${selectedStakeholderTypes.length !== 1 ? 's' : ''}`
                    }
                  </Button>
                </Box>

                {/* Loading Progress */}
                {isGeneratingMultiStakeholder && (
                  <Box mb={3}>
                    <LinearProgress />
                    <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                      Creating customized communications for each stakeholder type...
                    </Typography>
                  </Box>
                )}

                {/* Generated Outputs */}
                {Object.keys(multiStakeholderOutputs).length > 0 && (
                  <Box>
                    <Typography variant="h6" gutterBottom>
                      Generated Communications:
                    </Typography>
                    <Box display="flex" flexDirection="column" gap={2}>
                      {Object.entries(multiStakeholderOutputs).map(([stakeholderType, content]) => (
                        <Card key={stakeholderType} variant="outlined">
                          <CardContent>
                            <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                              <Typography variant="h6" color="primary">
                                {stakeholderType.charAt(0).toUpperCase() + stakeholderType.slice(1)} Communication
                              </Typography>
                              <IconButton
                                onClick={() => navigator.clipboard.writeText(content)}
                                size="small"
                                title={`Copy ${stakeholderType} communication`}
                              >
                                <ContentCopy />
                              </IconButton>
                            </Box>
                            <Paper
                              sx={{
                                p: 2,
                                backgroundColor: 'grey.50',
                                fontFamily: 'monospace',
                                fontSize: '0.9rem',
                                whiteSpace: 'pre-wrap',
                                maxHeight: '300px',
                                overflow: 'auto'
                              }}
                            >
                              {content}
                            </Paper>
                          </CardContent>
                        </Card>
                      ))}
                    </Box>
                  </Box>
                )}

                {/* Help Text */}
                {Object.keys(multiStakeholderOutputs).length === 0 && !isGeneratingMultiStakeholder && (
                  <Alert severity="info">
                    <Typography variant="body2">
                      <strong>How Multi-Stakeholder Works:</strong><br/>
                      1. Select the stakeholder groups you want to communicate with<br/>
                      2. Click the generate button to create customized messages<br/>
                      3. Each stakeholder type gets a tailored version focusing on their specific needs<br/>
                      4. Copy individual communications or use the combined output
                    </Typography>
                  </Alert>
                )}
              </CardContent>
            </Card>
          </TabPanel>
        </Paper>

        <Snackbar
          open={showCopySuccess}
          autoHideDuration={3000}
          onClose={() => setShowCopySuccess(false)}
          message="Communication copied to clipboard!"
        />
      </Container>
    </ThemeProvider>
  );
}

export default AIEnhancedApp;
