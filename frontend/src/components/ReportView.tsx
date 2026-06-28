import React, { useEffect, useState } from "react";
import axios from "axios";

interface Report {
  total_students?: number;
  passed_students?: number;
  failed_students?: number;
  highest_marks?: number;
  lowest_marks?: number;
  average_marks?: number;
  average_attendance?: number;
  average_Attendance?: number;
  grade_distribution?: Record<string, number>;
}

const ReportView: React.FC = () => {
  const [report, setReport] = useState<Report | null>(null);

  useEffect(() => {
    axios
      .get("/api/report")
      .then((res) => setReport(res.data.report))
      .catch(() => {
        setReport(null);
      });
  }, []);

  const averageAttendance = report?.average_attendance ?? report?.average_Attendance ?? 0;
  const averageMarks = report?.average_marks ?? 0;

  return (
    <div style={{ border: "1px solid #ccc", padding: "20px", margin: "20px", borderRadius: "8px" }}>
      <h2 style={{ color: "#333" }}>Final Report</h2>
      {report && (
        <ul style={{ listStyle: "none", padding: 0 }}>
          <li>Total Students: {report.total_students ?? 0}</li>
          <li>Passed: {report.passed_students ?? 0}</li>
          <li>Failed: {report.failed_students ?? 0}</li>
          <li>Highest Marks: {report.highest_marks ?? 0}</li>
          <li>Lowest Marks: {report.lowest_marks ?? 0}</li>
          <li>Average Marks: {averageMarks.toFixed(2)}</li>
          <li>Average Attendance: {averageAttendance.toFixed(2)}</li>
        </ul>
      )}
    </div>
  );
};

export default ReportView;
