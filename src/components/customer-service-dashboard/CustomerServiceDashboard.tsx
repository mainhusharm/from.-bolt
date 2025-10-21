import React from 'react';
import { tickets, faqs } from './data';
import { Ticket, Faq } from './types';
import './styles.css';

const CustomerServiceDashboard: React.FC = () => {
  const getStatusClass = (status: Ticket['status']) => {
    switch (status) {
      case 'Open':
        return 'status-badge open';
      case 'In Progress':
        return 'status-badge in-progress';
      case 'Closed':
        return 'status-badge closed';
      default:
        return 'status-badge';
    }
  };

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h1>Customer Service Dashboard</h1>
        <p className="subtitle">Monitor active tickets and browse common questions</p>
      </div>

      <div className="tickets-section">
        <h2>Active Tickets</h2>
        <table className="tickets-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Subject</th>
              <th>Customer</th>
              <th>Status</th>
              <th>Last Update</th>
            </tr>
          </thead>
          <tbody>
            {tickets.map((ticket: Ticket) => (
              <tr key={ticket.id}>
                <td>{ticket.id}</td>
                <td>{ticket.subject}</td>
                <td>{ticket.customer}</td>
                <td>
                  <span className={getStatusClass(ticket.status)}>{ticket.status}</span>
                </td>
                <td>{new Date(ticket.lastUpdate).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="faq-section">
        <h2>Frequently Asked Questions</h2>
        <ul>
          {faqs.map((faq: Faq) => (
            <li key={faq.id} className="faq-item">
              <strong className="faq-question">{faq.question}</strong>
              <p className="faq-answer">{faq.answer}</p>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default CustomerServiceDashboard;
