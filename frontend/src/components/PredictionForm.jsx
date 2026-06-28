import { useState } from "react";
import axios from "axios";

function PredictionForm() {
  const [form, setForm] = useState({ study_hours: "", attendance: "", marks: "", performance_score: "" });
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await axios.post("/api/ml/predict", form);
    setResult(res.data.predicted_grade);
  };

  return (
    <div>
      <h2>Predict Student Grade</h2>
      <form onSubmit={handleSubmit}>
        <input name="study_hours" placeholder="Study Hours" onChange={handleChange} />
        <input name="attendance" placeholder="Attendance (%)" onChange={handleChange} />
        <input name="marks" placeholder="Marks" onChange={handleChange} />
        <input name="performance_score" placeholder="Performance Score" onChange={handleChange} />
        <button type="submit">Predict</button>
      </form>
      {result && <h3>Predicted Grade: {result}</h3>}
    </div>
  );
}

export default PredictionForm;
