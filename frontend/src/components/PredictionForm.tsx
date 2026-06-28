import React, { useState } from "react";
import axios from "axios";

const PredictionForm: React.FC = () => {
  const [form, setForm] = useState({ studyhours: "", attendance: "", marks: "", performance: "" });
  const [result, setResult] = useState<string | null>(null);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await axios.post("/api/ml/predict", form);
      setResult(res.data.predicted_grade);
    } catch {
      setResult('Prediction failed');
    }
  };

  return (
    <div style={{ border: "1px solid #ccc", padding: "20px", margin: "20px", borderRadius: "8px" }}>
      <h2 style={{ color: "#333" }}>Predict Student Grade</h2>
      <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "10px" }}>
        <input name="studyhours" placeholder="StudyHours" onChange={handleChange} style={{ padding: "8px" }} />
        <input name="attendance" placeholder="Attendance (%)" onChange={handleChange} style={{ padding: "8px" }} />
        <input name="marks" placeholder="Marks" onChange={handleChange} style={{ padding: "8px" }} />
        <input name="performance" placeholder="Performance " onChange={handleChange} style={{ padding: "8px" }} />
        <button type="submit" style={{ backgroundColor: "#2196F3", color: "white", padding: "10px", border: "none", borderRadius: "5px", cursor: "pointer" }}>
          Predict
        </button>
      </form>
      {result && <h3 style={{ marginTop: "10px", color: "#333" }}>Predicted Grade: {result}</h3>}
    </div>
  );
};

export default PredictionForm;
