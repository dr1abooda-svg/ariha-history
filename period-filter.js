/* Shared temporal filtering for the atlas and timeline. */
(function (root) {
 "use strict";
 function parseYear(value) {
  const text = String(value ?? "").trim()
   .replace(/[٠-٩]/g, char => String(char.charCodeAt(0) - 0x660))
   .replace(/[۰-۹]/g, char => String(char.charCodeAt(0) - 0x6f0));
  if (!/^[0-9]{1,4}$/.test(text) || +text < 1) return null;
  return Number(text);
 }

 function matchesPeriod(event, period) {
  if (!period.valid) return false;
  const range = event.gregorianRange;
  if (period.undated) return !range;
  if (period.from === null && period.to === null) return true;
  return Boolean(range && (period.from === null || range[1] >= period.from)
   && (period.to === null || range[0] <= period.to));
 }

 function readPeriod(from, to, undated = false) {
  const start = parseYear(from);
  const end = parseYear(to);
  const valid = undated || ((!String(from ?? "").trim() || start !== null)
   && (!String(to ?? "").trim() || end !== null)
   && (start === null || end === null || start <= end));
  return {from: start, to: end, undated, valid};
 }

 function appendPeriod(params, period) {
  if (!period.valid) return;
  if (period.undated) {
   params.set("undated", "1");
  } else {
   if (period.from !== null) params.set("from", period.from);
   if (period.to !== null) params.set("to", period.to);
  }
 }

 const api = {appendPeriod, matchesPeriod, readPeriod};
 if (typeof module === "object") module.exports = api;
 else root.ArihaPeriod = api;
})(globalThis);
