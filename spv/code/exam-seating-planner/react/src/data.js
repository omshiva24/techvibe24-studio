// Starting data and colours for Exam Seating Planner (React). © 2026 P Om Shiva. All rights reserved.
export const KEY = 'exam-seating-planner-react-v1';
export const COLORS = [
  '#3a86ff',
  '#fb5607',
  '#2a9d8f',
  '#8338ec',
  '#ff006e',
  '#6a994e',
  '#d4a017',
  '#495057'
];

const newId = () => Math.random().toString(36).slice(2, 9);
export const emptyBranch = () => ({
  id: newId(),
  name: '',
  prefix: '',
  from: '',
  to: '',
  skip: ''
});
export const emptyHall = () => ({ id: newId(), name: '', rows: '', benches: '', perBench: '2' });

export function blank() {
  return {
    exam: { name: '', date: '', session: 'FN' },
    branches: [emptyBranch()],
    halls: [emptyHall()],
    strict: true
  };
}

export function sample() {
  return {
    exam: { name: 'End Semester Exam · Nov/Dec 2026', date: '2027-01-18', session: 'FN' },
    branches: [
      { id: newId(), name: 'CSE', prefix: '23CS', from: '001', to: '060', skip: '007, 015' },
      { id: newId(), name: 'ECE', prefix: '23EC', from: '001', to: '045', skip: '' },
      { id: newId(), name: 'MECH', prefix: '23ME', from: '001', to: '030', skip: '' }
    ],
    halls: [
      { id: newId(), name: 'Hall A (Room 101)', rows: '8', benches: '4', perBench: '2' },
      { id: newId(), name: 'Hall B (Room 102)', rows: '8', benches: '4', perBench: '2' },
      { id: newId(), name: 'Hall C (Room 201)', rows: '6', benches: '4', perBench: '2' }
    ],
    strict: true
  };
}

export const seatsIn = h =>
  (parseInt(h.rows, 10) || 0) * (parseInt(h.benches, 10) || 0) * (parseInt(h.perBench, 10) || 0);

export function examLine(exam) {
  const date = exam.date
    ? new Date(exam.date + 'T00:00').toLocaleDateString('en-IN', {
        day: 'numeric',
        month: 'short',
        year: 'numeric'
      })
    : '';
  return [exam.name || 'Exam seating plan', date, exam.session].filter(Boolean).join(' · ');
}
