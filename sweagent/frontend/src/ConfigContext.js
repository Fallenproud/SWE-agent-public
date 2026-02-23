import React, { createContext, useState, useEffect } from "react";
import axios from "axios";

export const ConfigContext = createContext();

export const ConfigProvider = ({ children }) => {
  const [config, setConfig] = useState({
    APP_TITLE: "SWE-agent",
    LOGO_URL: "/static/logo.png",
    GITHUB_URL: "https://github.com/princeton-nlp/swe-agent",
    DISCORD_URL: "https://discord.gg/AVEFbBn2rH",
    FOOTER_TEXT: "© 2024 SWE-agent Team",
    DEFAULT_MODEL: "gpt4",
    SHOW_HEADER_LINKS: true,
  });

  useEffect(() => {
    // In development, the proxy handles this. In production, it's relative.
    axios
      .get("/config")
      .then((response) => {
        if (response.data) {
          setConfig((prevConfig) => ({
            ...prevConfig,
            ...response.data,
          }));
        }
      })
      .catch((error) => {
        console.error("Error fetching config:", error);
      });
  }, []);

  return (
    <ConfigContext.Provider value={config}>{children}</ConfigContext.Provider>
  );
};
