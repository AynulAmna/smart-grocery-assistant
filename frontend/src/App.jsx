import { useState, useEffect, useCallback } from 'react'
import axios from 'axios'
import Assistant from './components/Assistant'
import GroceryList from './components/GroceryList'
import SmartPanel from './components/SmartPanel'

const API_URL = "http://localhost:8000/api";

function App() {
  const [list, setList] = useState([]);
  const [reminders, setReminders] = useState({ expiry: [], predictions: [] });

  // Stable fetch function
  const fetchData = useCallback(async () => {
    try {
      const [listRes, remindersRes] = await Promise.all([
        axios.get(`${API_URL}/list`),
        axios.get(`${API_URL}/reminders`)
      ]);

      // Schedule state updates asynchronously
      setTimeout(() => {
        setList(listRes.data);
        setReminders(remindersRes.data);
      }, 0);

    } catch (err) {
      console.error(err);
    }
  }, []);

  useEffect(() => {
    let isMounted = true;

    const loadData = async () => {
      if (!isMounted) return;
      await fetchData();
    };

    loadData(); // initial fetch

    const interval = setInterval(loadData, 10000); // poll every 10s

    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, [fetchData]);

  return (
    <div className="dashboard">
      <header className="main-header">
        <h1>🛒 Smart Grocery Assistant</h1>
      </header>

      <div className="grid-container">
        <div className="col-left">
          <Assistant refreshList={fetchData} />
        </div>

        <div className="col-center">
          <GroceryList items={list} refreshList={fetchData} />
        </div>

        <div className="col-right">
          <SmartPanel reminders={reminders} refreshList={fetchData} />
        </div>
      </div>
    </div>
  )
}

export default App
