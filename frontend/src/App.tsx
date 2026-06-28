import React, { useEffect, useState } from "react";
import axios from "axios";

import DataTable from "./components/DataTable";
import PredictionForm from "./components/PredictionForm";
import AnalysisCharts from "./components/AnalysisCharts";
import ReportView from "./components/ReportView";

const App: React.FC = () => {
  const [transformReady, setTransformReady] = useState(false);
  const [transformError, setTransformError] = useState<string | null>(null);

  useEffect(() => {
    axios
      .get("/api/transform")
      .then(() => setTransformReady(true))
      .catch(() => setTransformError("Unable to prepare transformed data."));
  }, []);

  return (
    <div style={{ fontFamily: "Arial, sans-serif", padding: "20px", backgroundColor: "#f9f9f9" }}>
      <h1 style={{ textAlign: "center", color: "#2c3e50", marginBottom: "30px" }}>
        🎓 Student Performance Dashboard
      </h1>

      {transformError ? (
        <div style={{ color: "red", margin: "20px" }}>{transformError}</div>
      ) : transformReady ? (
        <>
          {/* Report summary */}
          <ReportView />

          {/* Prediction form */}
          <PredictionForm />

          {/* Charts */}
          <AnalysisCharts />

          {/* Data tables */}
          <DataTable endpoint="/api/analyze/group" title="Grade Grouping" />
          <DataTable endpoint="/api/analyze/sort/Marks" title="Students Sorted by Marks" />
          
          <DataTable endpoint="/api/transform" title="Transformed Dataset" />
        </>
      ) : (
        <p style={{ color: "#888", margin: "20px" }}>Preparing data, please wait...</p>
      )}
    </div>
  );
};

export default App;
