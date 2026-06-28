const fraudTypeSelect = document.getElementById("id_fraud_type");
const customFraudField = document.getElementById("customFraudField");

function toggleCustomFraudField() {
    if (!fraudTypeSelect || !customFraudField) return;

    if (fraudTypeSelect.value === "other") {
        customFraudField.style.display = "flex";
    } else {
        customFraudField.style.display = "none";
    }
}

toggleCustomFraudField();

if (fraudTypeSelect) {
    fraudTypeSelect.addEventListener("change", toggleCustomFraudField);
}