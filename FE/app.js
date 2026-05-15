fetch("http://127.0.0.1:5000/api/health")
  .then((response) => response.json())
  .then((data) => {
    document.getElementById("status").textContent = `BE: ${data.app} | ${data.status}`;
  })
  .catch(() => {
    document.getElementById("status").textContent = "Không kết nối được BE";
  });