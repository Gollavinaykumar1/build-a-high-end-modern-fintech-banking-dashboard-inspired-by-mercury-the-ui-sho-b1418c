# LLM Output

=== FILE: src/App.jsx ===
import React, { useState, useEffect, useCallback, useRef } from 'react';
import { HashRouter, Routes, Route } from 'react-router-dom';
import axios from 'axios';
import { ToastContainer } from 'react-toastify';
import { format } from 'date-fns';
import { useForm } from 'react-hook-form';
import { BiArrowBack } from 'react-icons/bi';
import { RiMoneyDollarBoxFill } from 'react-icons/ri';
import { clsx } from 'clsx';

const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const App = () => {
  const [user, setUser] = useState(null);
  const [transactions, setTransactions] = useState([]);
  const [balance, setBalance] = useState(0);
  const [inflow, setInflow] = useState(0);
  const [outflow, setOutflow] = useState(0);
  const [activeCards, setActiveCards] = useState(0);
  const [quickTransfer, setQuickTransfer] = useState({ recipient: '', amount: '', date: '' });
  const [expenseList, setExpenseList] = useState([]);
  const [categoryFilter, setCategoryFilter] = useState('all');
  const [totalSpent, setTotalSpent] = useState(0);

  const { register, handleSubmit, reset } = useForm();

  const login = useCallback(async () => {
    try {
      const response = await axios.post(`${BASE_URL}/login`, {
        username: 'user',
        password: 'password',
      });
      setUser(response.data);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const getTransactions = useCallback(async () => {
    try {
      const response = await axios.get(`${BASE_URL}/transactions`);
      const safeList = Array.isArray(response.data) ? response.data : (response.data?.items || []);
      setTransactions(safeList);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const getBalance = useCallback(async () => {
    try {
      const response = await axios.get(`${BASE_URL}/balance`);
      setBalance(response.data.balance);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const getInflow = useCallback(async () => {
    try {
      const response = await axios.get(`${BASE_URL}/inflow`);
      setInflow(response.data.inflow);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const getOutflow = useCallback(async () => {
    try {
      const response = await axios.get(`${BASE_URL}/outflow`);
      setOutflow(response.data.outflow);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const getActiveCards = useCallback(async () => {
    try {
      const response = await axios.get(`${BASE_URL}/active-cards`);
      setActiveCards(response.data.activeCards);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const handleQuickTransfer = useCallback(async (data) => {
    try {
      const response = await axios.post(`${BASE_URL}/transfer`, data);
      console.log(response.data);
      reset();
    } catch (error) {
      console.error(error);
    }
  }, [reset]);

  const handleExpenseSubmit = useCallback(async (data) => {
    try {
      const response = await axios.post(`${BASE_URL}/expenses`, data);
      console.log(response.data);
      reset();
    } catch (error) {
      console.error(error);
    }
  }, [reset]);

  const getExpenses = useCallback(async () => {
    try {
      const response = await axios.get(`${BASE_URL}/expenses`);
      const safeList = Array.isArray(response.data) ? response.data : (response.data?.items || []);
      setExpenseList(safeList);
    } catch (error) {
      console.error(error);
    }
  }, []);

  const calculateTotalSpent = useCallback(() => {
    const total = expenseList.reduce((acc, expense) => acc + expense.amount, 0);
    setTotalSpent(total);
  }, [expenseList]);

  useEffect(() => {
    login();
    getTransactions();
    getBalance();
    getInflow();
    getOutflow();
    getActiveCards();
    getExpenses();
  }, [login, getTransactions, getBalance, getInflow, getOutflow, getActiveCards, getExpenses]);

  useEffect(() => {
    calculateTotalSpent();
  }, [expenseList]);

  const handleCategoryFilter = (category) => {
    setCategoryFilter(category);
  };

  const filteredExpenses = expenseList.filter((expense) => {
    if (categoryFilter === 'all') return true;
    return expense.category === categoryFilter;
  });

  return (
    <div className="h-screen w-screen flex flex-col bg-gray-900">
      <Header user={user} />
      <main className="flex-1 overflow-y-auto">
        <HashRouter>
          <Routes>
            <Route
              path="/"
              element={
                <Dashboard
                  balance={balance}
                  inflow={inflow}
                  outflow={outflow}
                  activeCards={activeCards}
                  transactions={transactions}
                  quickTransfer={quickTransfer}
                  handleQuickTransfer={handleQuickTransfer}
                  register={register}
                  handleSubmit={handleSubmit}
                  handleExpenseSubmit={handleExpenseSubmit}
                  expenseList={filteredExpenses}
                  categoryFilter={categoryFilter}
                  handleCategoryFilter={handleCategoryFilter}
                  totalSpent={totalSpent}
                />
              }
            />
          </Routes>
        </HashRouter>
      </main>
      <Footer />
      <ToastContainer />
    </div>
  );
};

const Header = ({ user }) => {
  return (
    <nav className="bg-gray-800 p-4 flex justify-between items-center">
      <h1 className="text-2xl font-bold text-white">Fintech Dashboard</h1>
      <div className="flex items-center">
        <span className="mr-4 text-white">{user?.username}</span>
        <button className="bg-gray-700 hover:bg-gray-600 px-4 py-2 rounded-md text-white">
          Logout
        </button>
      </div>
    </nav>
  );
};

const Dashboard = ({
  balance,
  inflow,
  outflow,
  activeCards,
  transactions,
  quickTransfer,
  handleQuickTransfer,
  register,
  handleSubmit,
  handleExpenseSubmit,
  expenseList,
  categoryFilter,
  handleCategoryFilter,
  totalSpent,
}) => {
  return (
    <div className="p-4 flex flex-col">
      <h2 className="text-2xl font-bold text-white mb-4">Overview</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard title="Balance" value={balance} icon={<RiMoneyDollarBoxFill />} />
        <MetricCard title="Monthly Inflow" value={inflow} icon={<RiMoneyDollarBoxFill />} />
        <MetricCard title="Monthly Outflow" value={outflow} icon={<RiMoneyDollarBoxFill />} />
        <MetricCard title="Active Cards" value={activeCards} icon={<RiMoneyDollarBoxFill />} />
      </div>
      <h2 className="text-2xl font-bold text-white mb-4 mt-8">Quick Transfer</h2>
      <form
        onSubmit={handleSubmit(handleQuickTransfer)}
        className="flex flex-col p-4 bg-gray-700 rounded-md"
      >
        <label className="text-white mb-2">Recipient Name</label>
        <input
          type="text"
          {...register('recipientName')}
          className="p-2 bg-gray-600 rounded-md mb-4"
        />
        <label className="text-white mb-2">Amount</label>
        <input
          type="number"
          {...register('amount')}
          className="p-2 bg-gray-600 rounded-md mb-4"
        />
        <label className="text-white mb-2">Date</label>
        <input
          type="date"
          {...register('date')}
          className="p-2 bg-gray-600 rounded-md mb-4"
        />
        <button
          type="submit"
          className="bg-gray-800 hover:bg-gray-700 px-4 py-2 rounded-md text-white"
        >
          Transfer
        </button>
      </form>
      <h2 className="text-2xl font-bold text-white mb-4 mt-8">Transaction History</h2>
      <table className="w-full table-auto text-white">
        <thead className="bg-gray-700">
          <tr>
            <th className="px-4 py-2">Date</th>
            <th className="px-4 py-2">Description</th>
            <th className="px-4 py-2">Amount</th>
          </tr>
        </thead>
        <tbody>
          {transactions.map((transaction) => (
            <tr key={transaction.id} className="bg-gray-600">
              <td className="px-4 py-2">{format(new Date(transaction.date), 'yyyy-MM-dd')}</td>
              <td className="px-4 py-2">{transaction.description}</td>
              <td className="px-4 py-2">{transaction.amount}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <h2 className="text-2xl font-bold text-white mb-4 mt-8">Expenses</h2>
      <div className="flex flex-col">
        <form
          onSubmit={handleSubmit(handleExpenseSubmit)}
          className="flex flex-col p-4 bg-gray-700 rounded-md"
        >
          <label className="text-white mb-2">Description</label>
          <input
            type="text"
            {...register('description')}
            className="p-2 bg-gray-600 rounded-md mb-4"
          />
          <label className="text-white mb-2">Amount</label>
          <input
            type="number"
            {...register('amount')}
            className="p-2 bg-gray-600 rounded-md mb-4"
          />
          <label className="text-white mb-2">Category</label>
          <select
            {...register('category')}
            className="p-2 bg-gray-600 rounded-md mb-4"
          >
            <option value="food">Food</option>
            <option value="transport">Transport</option>
            <option value="bills">Bills</option>
            <option value="entertainment">Entertainment</option>
            <option value="other">Other</option>
          </select>
          <label className="text-white mb-2">Date</label>
          <input
            type="date"
            {...register('date')}
            className="p-2 bg-gray-600 rounded-md mb-4"
          />
          <button
            type="submit"
            className="bg-gray-800 hover:bg-gray-700 px-4 py-2 rounded-md text-white"
          >
            Add Expense
          </button>
        </form>
        <div className="flex flex-wrap justify-center mt-4">
          <button
            onClick={() => handleCategoryFilter('all')}
            className={clsx(
              'px-4 py-2 rounded-md text-white',
              categoryFilter === 'all' ? 'bg-gray-800' : 'bg-gray-600 hover:bg-gray-700'
            )}
          >
            All
          </button>
          <button
            onClick={() => handleCategoryFilter('food')}
            className={clsx(
              'px-4 py-2 rounded-md text-white',
              categoryFilter === 'food' ? 'bg-gray-800' : 'bg-gray-600 hover:bg-gray-700'
            )}
          >
            Food
          </button>
          <button
            onClick={() => handleCategoryFilter('transport')}
            className={clsx(
              'px-4 py-2 rounded-md text-white',
              categoryFilter === 'transport' ? 'bg-gray-800' : 'bg-gray-600 hover:bg-gray-700'
            )}
          >
            Transport
          </button>
          <button
            onClick={() => handleCategoryFilter('bills')}
            className={clsx(
              'px-4 py-2 rounded-md text-white',
              categoryFilter === 'bills' ? 'bg-gray-800' : 'bg-gray-600 hover:bg-gray-700'
            )}
          >
            Bills
          </button>
          <button
            onClick={() => handleCategoryFilter('entertainment')}
            className={clsx(
              'px-4 py-2 rounded-md text-white',
              categoryFilter === 'entertainment' ? 'bg-gray-800' : 'bg-gray-600 hover:bg-gray-700'
            )}
          >
            Entertainment
          </button>
          <button
            onClick={() => handleCategoryFilter('other')}
            className={clsx(
              'px-4 py-2 rounded-md text-white',
              categoryFilter === 'other' ? 'bg-gray-800' : 'bg-gray-600 hover:bg-gray-700'
            )}
          >
            Other
          </button>
        </div>
        <table className="w-full table-auto text-white">
          <thead className="bg-gray-700">
            <tr>
              <th className="px-4 py-2">Date</th>
              <th className="px-4 py-2">Description</th>
              <th className="px-4 py-2">Amount</th>
              <th className="px-4 py-2">Category</th>
            </tr>
          </thead>
          <tbody>
            {expenseList.map((expense) => (
              <tr key={expense.id} className="bg-gray-600">
                <td className="px-4 py-2">{format(new Date(expense.date), 'yyyy-MM-dd')}</td>
                <td className="px-4 py-2">{expense.description}</td>
                <td className="px-4 py-2">{expense.amount}</td>
                <td className="px-4 py-2">{expense.category}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <h2 className="text-2xl font-bold text-white mb-4 mt-8">Total Spent</h2>
        <div className="p-4 bg-gray-700 rounded-md">
          <p className="text-white text-2xl">{totalSpent}</p>
        </div>
      </div>
    </div>
  );
};

const MetricCard = ({ title, value, icon }) => {
  return (
    <div className="p-4 bg-gray-700 rounded-md flex flex-col items-center">
      <h2 className="text-2xl font-bold text-white mb-4">{title}</h2>
      <div className="flex items-center mb-4">
        {icon}
        <p className="text-3xl font-bold text-white ml-4">{value}</p>
      </div>
    </div>
  );
};

const Footer = () => {
  return (
    <footer className="bg-gray-800 p-4 text-white text-center">
      &copy; 2024 Fintech Dashboard
    </footer>
  );
};

export default App;
=== END ===

=== FILE: src/main.jsx ===
import React from 'react';
import ReactDOM from 'react-dom';
import App from './App';

ReactDOM.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
  document.getElementById('root')
);
=== END ===

=== FILE: src/index.css ===
@tailwind base;
@tailwind components;
@tailwind utilities;
=== END ===

=== FILE: src/api.js ===
import axios from 'axios';

const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: BASE_URL,
});

export default api;
=== END ===