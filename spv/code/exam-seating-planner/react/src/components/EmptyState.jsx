// Shown before the first plan: a small checkerboard of seats.
export default function EmptyState() {
  const seats = [];
  for (let r = 0; r < 4; r++)
    for (let c = 0; c < 8; c++) {
      seats.push(
        <rect
          key={r + '-' + c}
          x={14 + c * 25 + (c >= 4 ? 6 : 0)}
          y={36 + r * 25}
          width="20"
          height="18"
          rx="4"
          fill={(r + c) % 2 ? '#8ecae6' : '#ffb703'}
        />
      );
    }
  return (
    <div className="empty">
      <svg viewBox="0 0 220 140" aria-hidden="true">
        <rect x="10" y="8" width="200" height="16" rx="4" fill="#14213d" />
        {seats}
      </svg>
      <h2>Your seating plan appears here</h2>
      <p>
        Add branches and halls on the left, then press <b>Plan seating</b>. New here? Press{' '}
        <b>Load sample</b>.
      </p>
    </div>
  );
}
