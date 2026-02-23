import { Link } from 'react-router-dom';

export default function Navbar() {
  return (
    <nav style={styles.nav}>
      <Link to="/" style={styles.logo}>StegoScan</Link>
      <div style={styles.links}>
        <Link to="/generate" style={styles.link}>Generate</Link>
        <Link to="/scan" style={styles.link}>Scan</Link>
      </div>
    </nav>
  );
}

const styles = {
  nav: {
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: '12px 24px',
    backgroundColor: '#1a1a2e',
    color: '#eee',
  },
  logo: {
    fontSize: '1.25rem',
    fontWeight: 'bold',
    color: '#eee',
    textDecoration: 'none',
  },
  links: { display: 'flex', gap: '16px' },
  link: {
    color: '#aaa',
    textDecoration: 'none',
  },
};
