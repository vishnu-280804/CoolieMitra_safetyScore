import { useState } from "react";
import axios from "axios";
import React from "react";
export default function History() {
  const [workerId, setWorkerId] = useState("");
  const [data, setData] = useState(null);

  const fetchHistory = async () => {
    const res = await axios.get(
      `http://127.0.0.1:5000/history/${workerId}`
    );
    setData(res.data);
  };

  return (
    <div className="p-10">
      <input
        placeholder="Worker ID"
        className="border p-2"
        onChange={(e) => setWorkerId(e.target.value)}
      />
      <button onClick={fetchHistory} className="ml-4 bg-primary px-4 py-2">
        Fetch History
      </button>

      {data && (
        <div className="mt-6">
          <p>Entry Score: {data.entry_score}</p>
          <p>Exit Score: {data.exit_score}</p>
          <p>Final Wage: ₹{data.final_wage}</p>
        </div>
      )}
    </div>
  );
}
