import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [url, setUrl] = useState("");
  const [format, setFormat] = useState("mp4");
  const [loading, setLoading] = useState(false);

  const handleDownload = async () => {
    if (!url.trim()) {
      alert("Ingrese una URL");
      return;
    }

    try {
      setLoading(true);

      const response = await axios.post(
        "http://localhost:8000/download/",
        {
          url,
          format,
        },
        {
          responseType: "blob",
        }
      );
      console.log(response.headers);

      const blob = new Blob([response.data]);

      const downloadUrl = window.URL.createObjectURL(blob);

      const disposition = response.headers["content-disposition"];

      let filename = "archivo";

      if (disposition) {
        const utf8Match = disposition.match(/filename\*=utf-8''(.+)/i);

        if (utf8Match && utf8Match[1]) {
          filename = decodeURIComponent(utf8Match[1]);
        }
      }
      const link = document.createElement("a");

      link.href = downloadUrl;
      link.download = filename;

      document.body.appendChild(link);
      link.click();
      link.remove();

      window.URL.revokeObjectURL(downloadUrl);

    } catch (error) {
      console.error(error);
      alert("Error al descargar");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>JCDownloader</h1>

      <input
        type="text"
        placeholder="Pegue la URL del video"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />

      <div className="format-container">
        <label>
          <input
            type="radio"
            value="mp4"
            checked={format === "mp4"}
            onChange={(e) => setFormat(e.target.value)}
          />
          MP4
        </label>

        <label>
          <input
            type="radio"
            value="mp3"
            checked={format === "mp3"}
            onChange={(e) => setFormat(e.target.value)}
          />
          MP3
        </label>
      </div>

      <button
        onClick={handleDownload}
        disabled={loading}
      >
        {loading ? "Descargando..." : "Descargar"}
      </button>
    </div>
  );
}

export default App;