// One labelled input box.
export default function Field({ label, value, onChange, wide, ...rest }) {
  return (
    <label className={wide ? 'field wide' : 'field'}>
      {label}
      <input value={value} onChange={e => onChange(e.target.value)} {...rest} />
    </label>
  );
}
