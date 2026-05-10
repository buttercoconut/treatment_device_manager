"""Sessions list page."""

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';

function Sessions() {
  const [sessions, setSessions] = useState([]);

  useEffect(() => {
    axios.get('http://localhost:8000/api/sessions')
      .then(res => setSessions(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div>
      <h2>Sessions</h2>
      <ul>
        {sessions.map(s => (
          <li key={s.id}>
            <Link to={<`/sessions/${s.id}`>}>Session {s.id} - {s.status}</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Sessions;
