"""Session detail page."""

import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';

function SessionDetail() {
  const { id } = useParams();
  const [session, setSession] = useState(null);

  useEffect(() => {
    axios.get(`http://localhost:8000/api/sessions/${id}`)
      .then(res => setSession(res.data))
      .catch(err => console.error(err));
  }, [id]);

  if (!session) return <div>Loading...</div>;

  return (
    <div>
      <h2>Session {session.id}</h2>
      <p>Status: {session.status}</p>
      <p>Patient ID: {session.patient_id}</p>
    </div>
  );
}

export default SessionDetail;
