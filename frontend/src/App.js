import React, { useState } from 'react';
import './App.css';

function App() {
    const [form, setForm] = useState({
        Age: '',
        Gender: 'Male',
        Tenure: '',
        UsageFrequency: '',
        SupportCalls: '',
        PaymentDelay: '',
        SubscriptionType: 'Basic',
        ContractLength: 'Monthly',
        TotalSpend: '',
        LastInteraction: ''
    });
    const [prediction, setPrediction] = useState(null);
    const [loading, setLoading] = useState(false);

    const handleChange = (e) => {
        setForm({ ...form, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setPrediction(null);
        // Replace with your backend endpoint
        const response = await fetch('http://localhost:5000/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(form)
        });
        const data = await response.json();
        setPrediction(data);
        setLoading(false);
    };

    return (
        <div className="container">
            <h1>Insurance Churn Prediction</h1>
            <form onSubmit={handleSubmit} className="form">
                <label>Age:<input type="number" name="Age" value={form.Age} onChange={handleChange} required /></label>
                <label>Gender:
                    <select name="Gender" value={form.Gender} onChange={handleChange}>
                        <option value="Male">Male</option>
                        <option value="Female">Female</option>
                    </select>
                </label>
                <label>Tenure:<input type="number" name="Tenure" value={form.Tenure} onChange={handleChange} required /></label>
                <label>Usage Frequency:<input type="number" name="UsageFrequency" value={form.UsageFrequency} onChange={handleChange} required /></label>
                <label>Support Calls:<input type="number" name="SupportCalls" value={form.SupportCalls} onChange={handleChange} required /></label>
                <label>Payment Delay:<input type="number" name="PaymentDelay" value={form.PaymentDelay} onChange={handleChange} required /></label>
                <label>Subscription Type:
                    <select name="SubscriptionType" value={form.SubscriptionType} onChange={handleChange}>
                        <option value="Basic">Basic</option>
                        <option value="Standard">Standard</option>
                        <option value="Premium">Premium</option>
                    </select>
                </label>
                <label>Contract Length:
                    <select name="ContractLength" value={form.ContractLength} onChange={handleChange}>
                        <option value="Monthly">Monthly</option>
                        <option value="Quarterly">Quarterly</option>
                        <option value="Annual">Annual</option>
                    </select>
                </label>
                <label>Total Spend:<input type="number" name="TotalSpend" value={form.TotalSpend} onChange={handleChange} required /></label>
                <label>Last Interaction:<input type="number" name="LastInteraction" value={form.LastInteraction} onChange={handleChange} required /></label>
                <button type="submit" disabled={loading}>{loading ? 'Predicting...' : 'Predict Churn'}</button>
            </form>
            {prediction && (
                <div className="result">
                    <h2>Prediction Result</h2>
                    <p><strong>Churn Probability:</strong> {prediction.churn_probability}</p>
                    <p><strong>Churn Risk Segment:</strong> {prediction.churn_risk_segment}</p>
                </div>
            )}
        </div>
    );
}

export default App;
