// Why I made this, and who made it.
export default function About() {
  return (
    <section className="about" id="about">
      <h2>Why I made this</h2>
      <p>
        Before every exam, someone in the department spends hours on a spreadsheet, moving roll
        numbers around so that friends from the same class do not sit together. One small mistake
        and the whole chart is printed again. I made <b>Exam Seating Planner</b> so that this job
        takes one minute: type the branches and the halls, press one button, and print the charts,
        the door notices and a seat list for every student. It is free, it runs in your browser, and
        nothing you type leaves your computer.
      </p>
      <p className="by">
        Made by <b>P Om Shiva</b>, M.Tech CSE (2nd year), Pondicherry University ·{' '}
        <a href="https://youtube.com/@techvibe24" target="_blank" rel="noopener">
          TechVibe24 on YouTube
        </a>
      </p>
      <p className="rights">
        © 2026 P Om Shiva. All rights reserved. This code is public to read, not to copy.
      </p>
    </section>
  );
}
