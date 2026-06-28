import React, { useEffect, useState } from "react";
import axios from "axios";

interface DataTableProps {
  endpoint: string;
  title: string;
}

const DataTable: React.FC<DataTableProps> = ({ endpoint, title }) => {
  const [data, setData] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    setError(null);

    axios
      .get(endpoint)
      .then((res) => {
        const fetched = res.data;
        if (Array.isArray(fetched)) {
          setData(fetched);
        } else if (Array.isArray((fetched as any).data)) {
          setData((fetched as any).data);
        } else {
          setData([]);
          setError('Unexpected response from server');
        }
      })
      .catch(() => {
        setData([]);
        setError('Unable to load table data');
      })
      .finally(() => {
        setLoading(false);
      });
  }, [endpoint]);

  if (loading) return <p style={{ color: "#888" }}>Loading...</p>;
  if (error) return <p style={{ color: "red" }}>{error}</p>;
  if (!Array.isArray(data) || data.length === 0)
    return <p style={{ color: "#888" }}>No data available</p>;

  const columns = Object.keys(data[0]);

  return (
    <div style={{ margin: "20px", padding: "20px", border: "1px solid #ddd", borderRadius: "8px" }}>
      <h2 style={{ color: "#333", marginBottom: "10px" }}>{title}</h2>
      <table style={{ width: "100%", borderCollapse: "collapse" }}>
        <thead>
          <tr style={{ backgroundColor: "#f2f2f2" }}>
            {columns.map((col) => (
              <th key={col} style={{ border: "1px solid #ccc", padding: "8px", textAlign: "left" }}>{col}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.map((row, i) => (
            <tr key={i} style={{ backgroundColor: i % 2 === 0 ? "#fafafa" : "white" }}>
              {columns.map((col) => (
                <td key={col} style={{ border: "1px solid #ccc", padding: "8px" }}>{row[col]}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default DataTable;
