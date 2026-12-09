"use client";

type TextFieldProps = {
  label: string;
  value: string;
  type?: "text" | "number" | "month" | "date";
  placeholder?: string;
  hint?: string;
  error?: string;
  disabled?: boolean;
  min?: string | number;
  max?: string | number;
  step?: string | number;
  onChange: (value: string) => void;
};

/** Plain controlled input that keeps the raw string (validated by the caller). */
export function TextField({
  label,
  value,
  type = "text",
  placeholder,
  hint,
  error,
  disabled = false,
  min,
  max,
  step,
  onChange,
}: TextFieldProps) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm text-slate-300">{label}</span>

      <input
        type={type}
        value={value}
        placeholder={placeholder}
        disabled={disabled}
        min={min}
        max={max}
        step={step}
        aria-invalid={error ? true : undefined}
        onChange={(event) => onChange(event.target.value)}
        className={`w-full rounded-lg border bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50 ${
          error ? "border-red-700" : "border-slate-700"
        }`}
      />

      {error ? (
        <span className="mt-1 block text-xs text-red-300">{error}</span>
      ) : (
        hint && <span className="mt-1 block text-xs text-slate-500">{hint}</span>
      )}
    </label>
  );
}
