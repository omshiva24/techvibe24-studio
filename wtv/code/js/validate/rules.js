// Validation rules with regular expressions (used by the page and by the test script)
const rules = {
  name:     { re: /^[A-Za-z ]{3,30}$/,          msg: "3-30 letters and spaces" },
  email:    { re: /^[\w.+-]+@[\w-]+\.[\w.-]+$/,  msg: "like name@example.com" },
  mobile:   { re: /^[6-9]\d{9}$/,                msg: "10 digits, starts with 6-9" },
  password: { re: /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^\w\s]).{8,}$/,
              msg: "8+ chars with upper, lower, digit and symbol" },
};

function validate(field, value) {
  const r = rules[field];
  return r.re.test(value) ? "OK" : "Invalid: " + r.msg;
}

if (typeof module !== "undefined") module.exports = { rules, validate };
