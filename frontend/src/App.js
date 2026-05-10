"""Main App component with routing."""

import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './views/Home';
import Sessions from './views/Sessions';
import SessionDetail from './views/SessionDetail';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/sessions" element={<Sessions />} />
        <Route path="/sessions/:id" element={<SessionDetail />} />
      </Routes>
    </Router>
  );
}

export default App;
