import { useState } from "react";
import { Button, TextField, Container, Typography, Paper } from "@mui/material";
import PieChart from "../components/PieChart";

const Homepage = () => {
  const [text, setText] = useState("");
  const [analysis, setAnalysis] = useState(false);

  const handleAnalyze = () => {

    if (!text.trim()) return;
    const mockResult = Math.random() < 0.5 ? "Hate Speech Detected" : "No Hate Speech Detected";
    setAnalysis(mockResult);
  };

  return (
    <Container maxWidth="sm" sx={{ mt: 4, display: "flex", flexDirection: "column", gap: 2 }}>
      <Typography variant="h4" align="center">Arabic Hate Speech Detector</Typography>
      <TextField
        label="Enter text here..."
        multiline
        rows={8}
        variant="outlined"
        fullWidth
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <Button variant="contained" color="primary" onClick={handleAnalyze} 
        sx={{ width: "30%", alignSelf: "center" }}>
        Analyze
      </Button>
      {analysis && (
        <>
            <Paper elevation={3} sx={{ p: 2, mt: 2, textAlign: "center", bgcolor: analysis.includes("No") ? "lightgreen" : "lightcoral" }}>
                <Typography variant="h6">{analysis}</Typography>
            </Paper>
            <PieChart />
        </>
      )}
    </Container>
  );
}

export default Homepage;
