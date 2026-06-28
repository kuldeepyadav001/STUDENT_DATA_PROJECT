import React, { useState } from "react";
import axios from "axios";

const UploadForm: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState<string>("");

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post("/api/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setMessage(res.data.message);
    } catch {
      setMessage("Error uploading file");
    }
  };

  return (
    <div style={{ border: "1px solid #ccc", padding: "20px", margin: "20px", borderRadius: "8px" }}>
      <h2 style={{ color: "#333" }}>Upload Student Dataset</h2>
      <form onSubmit={handleUpload} style={{ display: "flex", flexDirection: "column", gap: "10px" }}>
        <input type="file" accept=".csv" onChange={handleFileChange} style={{ padding: "5px" }} />
        <button type="submit" style={{ backgroundColor: "#4CAF50", color: "white", padding: "10px", border: "none", borderRadius: "5px", cursor: "pointer" }}>
          Upload
        </button>
      </form>
      {message && <p style={{ marginTop: "10px", color: "#555" }}>{message}</p>}
    </div>
  );
};

export default UploadForm;
