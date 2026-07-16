import "./Header.css";

function Header() {
  return (
    <header className="header">
      <div className="header-left">
        <div className="logo">
          🤖
        </div>

        <div>
          <h1>Support Copilot</h1>
          <p><p>
  I'm your LearnFlow AI Assistant.
</p></p>
        </div>
      </div>

      <div className="status">
        <span className="status-dot"></span>
        Online
      </div>
    </header>
  );
}

export default Header;