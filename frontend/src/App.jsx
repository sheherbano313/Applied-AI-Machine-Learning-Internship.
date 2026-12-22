
import { useEffect, useMemo, useState } from 'react'
import './App.css'

const API = 'http://127.0.0.1:8000'
const PAGE_SIZE = 20

function App() {
  const [jobs, setJobs] = useState([])
  const [selectedJob, setSelectedJob] = useState('JOB-001')
  const [candidates, setCandidates] = useState([])

  const [loading, setLoading] = useState(true)
  const [jobsLoading, setJobsLoading] = useState(true)
  const [error, setError] = useState('')
  const [search, setSearch] = useState('')
  const [page, setPage] = useState(1)
  const [selectedCandidate, setSelectedCandidate] = useState(null)
  const [refreshKey, setRefreshKey] = useState(0)

  // Load jobs from backend
  useEffect(() => {
    async function fetchJobs() {
      try {
        const response = await fetch(`${API}/jobs`)

        if (!response.ok) {
          throw new Error('Unable to load jobs')
        }

        const data = await response.json()
        setJobs(data)
      } catch (err) {
        console.error(err)
      } finally {
        setJobsLoading(false)
      }
    }

    fetchJobs()
  }, [])

  // Load rankings whenever selected job changes
  useEffect(() => {
    async function fetchRankings() {
      setLoading(true)
      setError('')
      setSelectedCandidate(null)
      setPage(1)

      try {
        const response = await fetch(
          `${API}/rank/dataset/${selectedJob}`
        )

        if (!response.ok) {
          throw new Error('Unable to load candidate rankings')
        }

        const data = await response.json()
        setCandidates(data)
      } catch (err) {
        setError(err.message)
        setCandidates([])
      } finally {
        setLoading(false)
      }
    }

    fetchRankings()
  }, [selectedJob, refreshKey])

  const selectedJobInfo = jobs.find(
    job => job.job_id === selectedJob
  )

  const averageScore = candidates.length
    ? Math.round(
        candidates.reduce(
          (sum, candidate) => sum + candidate.match_score,
          0
        ) / candidates.length
      )
    : 0

  const strongMatches = candidates.filter(
    candidate => candidate.match_score >= 80
  ).length

  const filteredCandidates = useMemo(() => {
    return candidates.filter(candidate =>
      String(candidate.candidate_id)
        .toLowerCase()
        .includes(search.toLowerCase())
    )
  }, [candidates, search])

  const totalPages = Math.max(
    1,
    Math.ceil(filteredCandidates.length / PAGE_SIZE)
  )

  const visibleCandidates = filteredCandidates.slice(
    (page - 1) * PAGE_SIZE,
    page * PAGE_SIZE
  )

  function getStatus(score) {
    if (score >= 80) return 'Strong Match'
    if (score >= 50) return 'Moderate Match'
    return 'Low Match'
  }

  function getStatusStyle(score) {
    if (score >= 80) return 'bg-emerald-50 text-emerald-700'
    if (score >= 50) return 'bg-amber-50 text-amber-700'
    return 'bg-rose-50 text-rose-700'
  }

  function getJobSkills() {
    return selectedJobInfo
      ? selectedJobInfo.required_skills || []
      : []
  }

  return (
    <div className="min-h-screen bg-[#f5f6fc] text-slate-800">

      {/* Sidebar */}
      <aside className="fixed left-0 top-0 z-20 hidden h-screen w-64 flex-col bg-[#11172b] px-5 py-7 text-white md:flex">

        <div className="mb-12 flex items-center gap-3 px-2">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-blue-500 to-violet-600 text-xl font-bold">
            R
          </div>

          <div>
            <h1 className="text-xl font-bold">
              Resume<span className="text-blue-400">AI</span>
            </h1>
            <p className="text-[10px] uppercase tracking-[2px] text-slate-400">
              Talent Intelligence
            </p>
          </div>
        </div>

        <p className="mb-4 px-3 text-[10px] font-semibold uppercase tracking-[2px] text-slate-500">
          Workspace
        </p>

        <nav className="space-y-2">
          <div className="rounded-xl bg-blue-600 px-4 py-3.5 font-medium">
            ◫ &nbsp; Overview
          </div>
          <div className="rounded-xl px-4 py-3.5 text-slate-400">
            ♙ &nbsp; Candidates
          </div>
          <div className="rounded-xl px-4 py-3.5 text-slate-400">
            ⌕ &nbsp; Job Matching
          </div>
          <div className="rounded-xl px-4 py-3.5 text-slate-400">
            ◈ &nbsp; Fairness Audit
          </div>
        </nav>

        <div className="mt-auto rounded-2xl border border-white/10 bg-white/5 p-4">
          <div className="mb-2 text-sm font-semibold">
            ✦ AI Engine
          </div>
          <p className="text-xs leading-5 text-slate-400">
            Skill-based ranking engine.
          </p>
          <div className="mt-3 flex items-center gap-2 text-xs text-emerald-400">
            <span className="h-2 w-2 rounded-full bg-emerald-400" />
            System operational
          </div>
        </div>

        <p className="mt-5 px-2 text-[11px] text-slate-500">
          ResumeAI v1.0
        </p>
      </aside>

      {/* Main */}
      <main className="min-h-screen md:ml-64">

        {/* Header */}
        <header className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-200 bg-white px-6 py-5 md:px-10">
          <div>
            <p className="text-xs uppercase tracking-widest text-blue-600">
              Workspace / Overview
            </p>
            <h2 className="mt-1 text-xl font-bold text-slate-900">
              Talent Dashboard
            </h2>
          </div>

          <div className="flex items-center gap-3">
            <button
              onClick={() => setRefreshKey(value => value + 1)}
              className="rounded-xl border border-slate-200 px-4 py-2.5 text-sm font-medium hover:bg-slate-50"
            >
              ↻ Refresh
            </button>

            <div className="flex items-center gap-3 rounded-xl bg-slate-100 px-3 py-2">
              <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-blue-500 to-violet-500 font-bold text-white">
                A
              </div>
              <span className="text-xs font-semibold">
                Administrator
              </span>
            </div>
          </div>
        </header>

        <div className="space-y-8 p-6 md:p-10">

          {/* Hero */}
          <section className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-[#172554] via-[#293c83] to-[#6544b8] p-7 text-white shadow-xl md:p-9">
            <div className="relative z-10 max-w-xl">
              <p className="mb-3 text-xs font-semibold uppercase tracking-[3px] text-blue-200">
                AI-powered recruitment
              </p>

              <h2 className="text-3xl font-bold leading-tight md:text-4xl">
                Find the right talent.
                <br />
                Make smarter decisions.
              </h2>

              <p className="mt-4 text-sm leading-6 text-blue-100">
                Discover skill-based candidate matches, explore ranking
                insights, and make informed recruitment decisions.
              </p>

              <div className="mt-6 inline-flex rounded-lg border border-white/20 bg-white/10 px-4 py-2 text-xs">
                ✦ Intelligent Candidate Ranking
              </div>
            </div>

            <div className="pointer-events-none absolute -right-10 -top-24 h-72 w-72 rounded-full border-[35px] border-white/10" />
            <div className="pointer-events-none absolute -bottom-32 right-32 h-64 w-64 rounded-full bg-blue-400/20 blur-3xl" />
          </section>

          {/* Job Selector */}
          <section className="rounded-2xl border border-slate-100 bg-white p-6 shadow-sm">
            <div className="flex flex-col justify-between gap-4 md:flex-row md:items-center">
              <div>
                <h3 className="font-bold text-slate-900">
                  Job Selection
                </h3>
                <p className="mt-1 text-xs text-slate-500">
                  Select a position to explore candidate rankings.
                </p>
              </div>

              <select
                value={selectedJob}
                onChange={event => {
                  setSelectedJob(event.target.value)
                  setSearch('')
                }}
                disabled={jobsLoading}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm outline-none focus:border-blue-400 md:w-80"
              >
                {jobs.map(job => (
                  <option key={job.job_id} value={job.job_id}>
                    {job.job_id} — {job.title}
                  </option>
                ))}
              </select>
            </div>

            {selectedJobInfo && (
              <div className="mt-5 border-t border-slate-100 pt-4">
                <p className="text-xs font-semibold text-slate-500">
                  REQUIRED SKILLS
                </p>
                <div className="mt-3 flex flex-wrap gap-2">
                  {getJobSkills().map(skill => (
                    <span
                      key={skill}
                      className="rounded-full bg-blue-50 px-3 py-1.5 text-xs font-medium text-blue-700"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </section>

          {/* Statistics */}
          <section>
            <div className="mb-5">
              <h3 className="text-lg font-bold text-slate-900">
                Platform Overview
              </h3>
              <p className="mt-1 text-xs text-slate-500">
                Recruitment insights for {selectedJob}
              </p>
            </div>

            <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">

              <StatCard
                label="Candidates"
                value={loading ? '...' : candidates.length}
                icon="♙"
                note="Ranked profiles"
                color="blue"
              />

              <StatCard
                label="Job Postings"
                value={jobsLoading ? '...' : jobs.length}
                icon="▤"
                note="Available positions"
                color="violet"
              />

              <StatCard
                label="Strong Matches"
                value={loading ? '...' : strongMatches}
                icon="✦"
                note="Scores of 80% or higher"
                color="emerald"
              />

              <StatCard
                label="Average Match"
                value={loading ? '...' : `${averageScore}%`}
                icon="◈"
                note="Across ranked candidates"
                color="amber"
              />

            </div>
          </section>

          {/* Ranking */}
          <section className="overflow-hidden rounded-2xl border border-slate-100 bg-white shadow-sm">

            <div className="flex flex-col justify-between gap-4 border-b border-slate-100 p-6 lg:flex-row lg:items-center">
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <h3 className="text-lg font-bold text-slate-900">
                    Candidate Intelligence
                  </h3>
                  <span className="rounded-full bg-emerald-50 px-2.5 py-1 text-[10px] font-bold uppercase text-emerald-700">
                    Live API
                  </span>
                </div>

                <p className="mt-1 text-xs text-slate-500">
                  Candidate rankings for {selectedJob}
                </p>
              </div>

              <input
                type="text"
                placeholder="Search candidate ID..."
                value={search}
                onChange={event => {
                  setSearch(event.target.value)
                  setPage(1)
                }}
                className="w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-2.5 text-sm outline-none focus:border-blue-400 lg:w-64"
              />
            </div>

            {loading && (
              <div className="p-12 text-center text-sm text-slate-500">
                Loading candidate rankings...
              </div>
            )}

            {error && (
              <div className="m-6 rounded-xl bg-rose-50 p-4 text-sm text-rose-700">
                {error}
              </div>
            )}

            {!loading && !error && (
              <>
                <div className="overflow-x-auto">
                  <table className="w-full min-w-[700px] text-left text-sm">
                    <thead className="bg-slate-50 text-[11px] uppercase tracking-wider text-slate-500">
                      <tr>
                        <th className="px-6 py-4">Rank</th>
                        <th className="px-6 py-4">Candidate</th>
                        <th className="px-6 py-4">Job ID</th>
                        <th className="px-6 py-4">Match Score</th>
                        <th className="px-6 py-4">Assessment</th>
                        <th className="px-6 py-4">Details</th>
                      </tr>
                    </thead>

                    <tbody className="divide-y divide-slate-100">
                      {visibleCandidates.map(candidate => (
                        <tr
                          key={candidate.candidate_id}
                          className="transition hover:bg-blue-50/40"
                        >
                          <td className="px-6 py-4">
                            <span className={`flex h-8 w-8 items-center justify-center rounded-lg font-bold ${
                              candidate.rank === 1
                                ? 'bg-amber-100 text-amber-700'
                                : 'bg-slate-100 text-slate-600'
                            }`}>
                              {candidate.rank}
                            </span>
                          </td>

                          <td className="px-6 py-4 font-semibold">
                            {candidate.candidate_id}
                          </td>

                          <td className="px-6 py-4 text-slate-500">
                            {candidate.job_id}
                          </td>

                          <td className="px-6 py-4">
                            <div className="flex items-center gap-3">
                              <span className="w-12 font-bold">
                                {candidate.match_score}%
                              </span>
                              <div className="h-2 w-20 overflow-hidden rounded-full bg-slate-100">
                                <div
                                  className="h-full rounded-full bg-gradient-to-r from-blue-500 to-violet-500"
                                  style={{
                                    width: `${candidate.match_score}%`
                                  }}
                                />
                              </div>
                            </div>
                          </td>

                          <td className="px-6 py-4">
                            <span className={`rounded-full px-3 py-1.5 text-[11px] font-semibold ${getStatusStyle(candidate.match_score)}`}>
                              {getStatus(candidate.match_score)}
                            </span>
                          </td>

                          <td className="px-6 py-4">
                            <button
                              onClick={() => setSelectedCandidate(candidate)}
                              className="rounded-lg border border-slate-200 px-3 py-2 text-xs font-medium text-blue-700 hover:bg-blue-50"
                            >
                              View
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>

                {filteredCandidates.length === 0 && (
                  <p className="p-8 text-center text-sm text-slate-500">
                    No matching candidate found.
                  </p>
                )}

                {/* Pagination */}
                <div className="flex flex-wrap items-center justify-between gap-4 border-t border-slate-100 px-6 py-4">
                  <p className="text-xs text-slate-400">
                    Showing {filteredCandidates.length === 0 ? 0 : (page - 1) * PAGE_SIZE + 1}
                    {' '}–{' '}
                    {Math.min(page * PAGE_SIZE, filteredCandidates.length)}
                    {' '}of {filteredCandidates.length} candidates
                  </p>

                  <div className="flex items-center gap-2">
                    <button
                      disabled={page === 1}
                      onClick={() => setPage(value => value - 1)}
                      className="rounded-lg border border-slate-200 px-3 py-2 text-xs disabled:opacity-40"
                    >
                      Previous
                    </button>

                    <span className="text-xs text-slate-500">
                      Page {page} / {totalPages}
                    </span>

                    <button
                      disabled={page >= totalPages}
                      onClick={() => setPage(value => value + 1)}
                      className="rounded-lg border border-slate-200 px-3 py-2 text-xs disabled:opacity-40"
                    >
                      Next
                    </button>
                  </div>
                </div>
              </>
            )}
          </section>

          {/* Candidate Details */}
          {selectedCandidate && (
            <section className="rounded-2xl border border-blue-100 bg-white p-6 shadow-sm">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div>
                  <p className="text-xs font-semibold uppercase tracking-wider text-blue-600">
                    Candidate Profile
                  </p>
                  <h3 className="mt-2 text-xl font-bold">
                    {selectedCandidate.candidate_id}
                  </h3>
                </div>

                <button
  onClick={() => setSelectedCandidate(null)}
  className="rounded-lg border px-3 py-2 text-sm hover:bg-slate-50"
>
  Close
</button>
              </div>

              <div className="mt-5 grid gap-4 sm:grid-cols-3">
                <DetailBox
                  label="Ranking"
                  value={`#${selectedCandidate.rank}`}
                />
                <DetailBox
                  label="Match Score"
                  value={`${selectedCandidate.match_score}%`}
                />
                <DetailBox
                  label="Assessment"
                  value={getStatus(selectedCandidate.match_score)}
                />
              </div>

              <div className="mt-6 grid gap-6 md:grid-cols-2">
                <div>
                  <h4 className="mb-3 text-sm font-bold text-emerald-700">
                    Matched Required Skills
                  </h4>
                  <div className="flex flex-wrap gap-2">
                    {(selectedCandidate.matched_required_skills || []).map(skill => (
                      <span key={skill} className="rounded-full bg-emerald-50 px-3 py-1.5 text-xs text-emerald-700">
                        {skill}
                      </span>
                    ))}
                    {!(selectedCandidate.matched_required_skills || []).length && (
                      <p className="text-xs text-slate-400">No matched skills reported.</p>
                    )}
                  </div>
                </div>

                <div>
                  <h4 className="mb-3 text-sm font-bold text-rose-700">
                    Missing Required Skills
                  </h4>
                  <div className="flex flex-wrap gap-2">
                    {(selectedCandidate.missing_required_skills || []).map(skill => (
                      <span key={skill} className="rounded-full bg-rose-50 px-3 py-1.5 text-xs text-rose-700">
                        {skill}
                      </span>
                    ))}
                    {!(selectedCandidate.missing_required_skills || []).length && (
                      <p className="text-xs text-slate-400">No missing skills reported.</p>
                    )}
                  </div>
                </div>
              </div>
            </section>
          )}

          {/* Fairness Audit */}
          <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
            <div className="flex items-center gap-3">
              <div className="rounded-xl bg-violet-50 p-3 text-xl text-violet-700">
                ◈
              </div>
              <div>
                <h3 className="font-bold text-slate-900">
                  Fairness & Responsible AI
                </h3>
                <p className="mt-1 text-xs text-slate-500">
                  Basic sensitive-attribute audit information
                </p>
              </div>
            </div>

            <p className="mt-4 text-sm leading-6 text-slate-600">
              The ranking engine calculates scores using job-related skills.
              Sensitive attributes are detected separately and are not used
              in the current skill-matching calculation.
            </p>

            <div className="mt-4 rounded-xl bg-amber-50 p-4 text-xs leading-5 text-amber-800">
              This is a basic audit check, not proof that the system is
              completely fair or free from bias. Human review is still needed.
            </div>
          </section>

          <footer className="pb-3 text-center text-xs text-slate-400">
            ResumeAI © 2026 · Intelligent Recruitment & Candidate Ranking
          </footer>

        </div>
      </main>
    </div>
  )
}

function StatCard({ label, value, icon, note, color }) {
  const colors = {
    blue: 'bg-blue-50 text-blue-600',
    violet: 'bg-violet-50 text-violet-600',
    emerald: 'bg-emerald-50 text-emerald-600',
    amber: 'bg-amber-50 text-amber-600'
  }

  return (
    <div className="rounded-2xl border border-slate-100 bg-white p-5 shadow-sm transition hover:-translate-y-1 hover:shadow-lg">
      <div className="flex items-center justify-between">
        <span className="text-sm text-slate-500">{label}</span>
        <span className={`rounded-xl p-3 text-xl ${colors[color]}`}>
          {icon}
        </span>
      </div>
      <h3 className="mt-5 text-3xl font-bold text-slate-900">
        {value}
      </h3>
      <p className="mt-2 text-xs text-slate-400">{note}</p>
    </div>
  )
}

function DetailBox({ label, value }) {
  return (
    <div className="rounded-xl bg-slate-50 p-4">
      <p className="text-xs text-slate-500">{label}</p>
      <p className="mt-2 font-bold text-slate-900">{value}</p>
    </div>
  )
}

export default App
