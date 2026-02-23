import Footer from "./components/Footer";
import { Routes, Route } from "react-router-dom";
import Run from "./Run";
import Header from "./components/Header";
import { ConfigProvider } from "./ConfigContext";
import "./static/font.css";
import "./static/index.css";

function App() {
  return (
    <ConfigProvider>
      <div>
        <Header />
        <Routes>
          <Route path="/" element={<Run />} />
        </Routes>
        <Footer />
      </div>
    </ConfigProvider>
  );
}

export default App;
