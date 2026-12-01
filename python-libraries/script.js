// script.js
// Browser version of cli_data_entry.py. Records stay in memory on this page.
// There is no server or database, so use the download button to keep them.

const fields = ["player", "college", "position", "nil_value", "draft_result", "rookie_contract"];
const records = [];

const form = document.getElementById("entry-form");
const errorMessage = document.getElementById("error-message");
const table = document.getElementById("records-table");
const tableBody = document.getElementById("records-body");
const emptyMessage = document.getElementById("empty-message");
const downloadButton = document.getElementById("download-button");

function formatMoney(value) {
  return "$" + Number(value).toLocaleString("en-US");
}

function showRecords() {
  tableBody.innerHTML = "";
  for (const record of records) {
    const row = document.createElement("tr");
    for (const field of fields) {
      const cell = document.createElement("td");
      if (field === "nil_value" || field === "rookie_contract") {
        cell.textContent = formatMoney(record[field]);
      } else {
        cell.textContent = record[field];
      }
      row.appendChild(cell);
    }
    tableBody.appendChild(row);
  }
  const hasRecords = records.length > 0;
  table.hidden = !hasRecords;
  downloadButton.hidden = !hasRecords;
  emptyMessage.hidden = hasRecords;
}

form.addEventListener("submit", function (event) {
  event.preventDefault();
  const record = {};
  const missing = [];

  for (const field of fields) {
    const value = form.elements[field].value.trim();
    if (value === "") {
      missing.push(field.replace("_", " "));
    }
    record[field] = value;
  }

  // Required fields cannot be empty, and the money fields must be whole numbers.
  if (missing.length > 0) {
    errorMessage.textContent = "Please fill in: " + missing.join(", ") + ".";
    return;
  }
  for (const field of ["nil_value", "rookie_contract"]) {
    if (!/^\d+$/.test(record[field])) {
      errorMessage.textContent = "Please use whole numbers only for the dollar amounts.";
      return;
    }
  }

  errorMessage.textContent = "";
  records.push(record);
  form.reset();
  showRecords();
});

function csvCell(value) {
  const text = String(value).replace(/"/g, '""');
  return '"' + text + '"';
}

downloadButton.addEventListener("click", function () {
  const lines = [fields.join(",")];
  for (const record of records) {
    lines.push(fields.map(function (field) { return csvCell(record[field]); }).join(","));
  }
  const blob = new Blob([lines.join("\n")], { type: "text/csv" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "nil_to_nfl_data_web.csv";
  link.click();
  URL.revokeObjectURL(link.href);
});

showRecords();
