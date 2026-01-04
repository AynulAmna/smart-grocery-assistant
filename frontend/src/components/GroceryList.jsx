import axios from 'axios';

export default function GroceryList({ items, refreshList }) {

    const handleDelete = async (id) => {
        try {
            await axios.post('http://localhost:8000/api/list/delete', { id });
            refreshList();
        } catch (err) {
            console.error(err);
        }
    };

    return (
        <div className="card-panel">
            <h2>📝 My Grocery List</h2>
            <div className="list-container">
                {items.length === 0 ? (
                    <p style={{ color: '#888' }}>Your list is empty.</p>
                ) : (
                    items.map(item => (
                        <div key={item.id} className="list-item">
                            <span>{item.item}</span>
                            <button className="icon-btn" onClick={() => handleDelete(item.id)}>
                                🗑️
                            </button>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
