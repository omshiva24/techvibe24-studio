import Field from './Field.jsx';

// Step 1: exam name, date and session.
export default function ExamForm({ exam, onChange }) {
  const set = (key, value) => onChange({ ...exam, [key]: value });
  return (
    <section className="step">
      <h2>
        <span className="n">1</span> Exam
      </h2>
      <Field
        label="Exam name"
        value={exam.name}
        placeholder="End Semester Exam"
        onChange={v => set('name', v)}
      />
      <div className="two">
        <Field label="Date" type="date" value={exam.date} onChange={v => set('date', v)} />
        <label className="field">
          Session
          <select value={exam.session} onChange={e => set('session', e.target.value)}>
            <option>FN</option>
            <option>AN</option>
          </select>
        </label>
      </div>
    </section>
  );
}
