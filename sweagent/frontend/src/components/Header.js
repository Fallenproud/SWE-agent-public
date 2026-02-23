import React, { useContext } from "react";
import "../static/header.css";
import { Link } from "react-router-dom";
import { ConfigContext } from "../ConfigContext";

const Header = () => {
  const config = useContext(ConfigContext);

  return (
    <>
      <header>
        <Link to={config.GITHUB_URL} target="_blank" rel="noopener noreferrer">
          <img
            src={config.LOGO_URL}
            style={{ height: 50, marginRight: 20 }}
            alt={config.APP_TITLE + " logo"}
          />
        </Link>
        {config.SHOW_HEADER_LINKS && (
          <>{/* Additional links can be added here if needed */}</>
        )}
      </header>
    </>
  );
};

export default Header;
