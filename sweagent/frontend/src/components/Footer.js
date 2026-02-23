import "../static/footer.css";
import React, { useContext } from "react";
import { ConfigContext } from "../ConfigContext";

const Footer = () => {
  const config = useContext(ConfigContext);
  return (
    <footer>
      <div>
        <p style={{ fontSize: "smaller" }}>{config.FOOTER_TEXT}</p>
      </div>
    </footer>
  );
};

export default Footer;
