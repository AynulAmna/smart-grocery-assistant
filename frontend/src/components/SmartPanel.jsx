import axios from 'axios';

export default function SmartPanel({ reminders, refreshList }) {

    // Parse "You bought X 8 days ago" -> "X" logic is brittle from string, 
    // but for demo we can just send "buy X" command or add directly.
    // Let's rely on simple string parsing or just Button "Add to List" that 
    // parses the suggestion text or we could have improved backend to send structured data.
    // The backend sends strings like "You bought milk 8 days ago..."

    // For a better UX, let's assume the user manually types or we upgrade backend later.
    // But wait, I updated main.py to send structured actions? 
    // No, `get_reminders` still returns list of strings from `logic.py`.
    // I can improve `logic.py` or just parse on frontend or just show text.
    // Let's just show text for now, maybe with a "Add" prompt safely.

    // Actually, let's just make it visual for now as per "Smart Grocery Shopping Assistant" 
    // where it proactively tells you.

    return (
        <div className="card-panel">
            <h2>🧠 Smart Insights</h2>

            <div className="section">
                <h3>⚠️ Expiry Alerts</h3>
                {reminders.expiry.length === 0 ? (
                    <p className="ok-text">No expiring items.</p>
                ) : (
                    reminders.expiry.map((msg, i) => (
                        <div key={i} className="alert-box expiry">
                            {msg}
                        </div>
                    ))
                )}
            </div>

            <div className="section">
                <h3>🔮 Predictions</h3>
                {reminders.predictions.length === 0 ? (
                    <p className="ok-text">No predictions yet.</p>
                ) : (
                    reminders.predictions.map((msg, i) => (
                        <div key={i} className="alert-box prediction">
                            {msg}
                            {/* Simple "Add" button that tries to extract item name would be cool,
                                but complex regex on frontend. keeping it simple. */}
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
