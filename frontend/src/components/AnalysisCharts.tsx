import React from "react";

const AnalysisCharts: React.FC = () => {
  return (
    <div style={{ margin: "20px", padding: "20px", border: "1px solid #ddd", borderRadius: "8px" }}>
      <h2 style={{ color: "#333" }}>Charts</h2>
      <img src="/api/charts/grades" alt="Grade Distribution" style={{ width: "400px", margin: "10px" }} />
      <img src="/api/charts/passfail" alt="Pass vs Fail" style={{ width: "400px", margin: "10px" }} />
      <img src="/api/charts/attendance_vs_marks" alt="Attendance vs Marks" style={{ width: "400px", margin: "10px" }} />
      <img src="/api/charts/study_vs_marks" alt="Study vs Marks" style={{ width: "400px", margin: "10px" }} />
    </div>
  );
};

export default AnalysisCharts;


