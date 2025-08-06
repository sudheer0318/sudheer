// ==== Full Project in One File ====
// This simplified single-phase code includes: React frontend, Express backend API, and placeholder blockchain logic.
// It simulates a blockchain-based food traceability system.

// === 1. index.js (Backend Entry Point) ===
const express = require("express");
const cors = require("cors");
const bodyParser = require("body-parser");
const app = express();

app.use(cors());
app.use(bodyParser.json());

// Simulated Blockchain Ledger
let blockchainLedger = {};

// Add Record API
app.post("/api/record", (req, res) => {
  const { batchId, location, temp, actor, timestamp } = req.body;
  if (!blockchainLedger[batchId]) blockchainLedger[batchId] = [];
  blockchainLedger[batchId].push({ location, temp, actor, timestamp });
  res.json({ success: true, message: "Record added." });
});

// Track Batch API
app.get("/api/track/:batchId", (req, res) => {
  const records = blockchainLedger[req.params.batchId];
  if (records) res.json(records);
  else res.status(404).json({ error: "Batch not found." });
});

// Start Server
app.listen(5000, () => console.log("Server running on port 5000"));


// === 2. client/src/App.js (React Frontend Entry) ===
import React, { useState } from "react";
import axios from "axios";

function App() {
  const [batchId, setBatchId] = useState("");
  const [records, setRecords] = useState([]);
  const [form, setForm] = useState({ batchId: "", location: "", temp: "", actor: "", timestamp: "" });

  const handleTrack = async () => {
    const res = await axios.get(`http://localhost:5000/api/track/${batchId}`);
    setRecords(res.data);
  };

  const handleAdd = async () => {
    await axios.post("http://localhost:5000/api/record", form);
    alert("Record added!");
  };

  return (
    <div className="p-10">
      <h1 className="text-3xl font-bold mb-4">Food Traceability System</h1>

      <div className="mb-6">
        <h2 className="text-xl font-semibold">Track a Batch</h2>
        <input placeholder="Batch ID" value={batchId} onChange={(e) => setBatchId(e.target.value)} />
        <button onClick={handleTrack}>Track</button>
        <ul>
          {records.map((r, i) => (
            <li key={i}>{r.timestamp}: {r.actor} at {r.location} (Temp: {r.temp}°C)</li>
          ))}
        </ul>
      </div>

      <div>
        <h2 className="text-xl font-semibold">Add Record</h2>
        <input placeholder="Batch ID" onChange={(e) => setForm({...form, batchId: e.target.value})} /><br/>
        <input placeholder="Location" onChange={(e) => setForm({...form, location: e.target.value})} /><br/>
        <input placeholder="Temp" onChange={(e) => setForm({...form, temp: e.target.value})} /><br/>
        <input placeholder="Actor" onChange={(e) => setForm({...form, actor: e.target.value})} /><br/>
        <input placeholder="Timestamp" onChange={(e) => setForm({...form, timestamp: e.target.value})} /><br/>
        <button onClick={handleAdd}>Submit</button>
      </div>
    </div>
  );
}

export default App;
