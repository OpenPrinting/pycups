#!/usr/bin/python3
"""Exercise getJobs against a CUPS test queue with job retention enabled."""

import sys
import cups


def test_get_jobs (printer):
    conn = cups.Connection ()
    # Cancel a held job so there is a retained document without printing it.
    job_id = conn.printFile (printer, __file__, "getJobs test",
                             {"job-hold-until": "indefinite"})
    try:
        conn.cancelJob (job_id)
        attrs = conn.getJobAttributes (job_id)
        assert attrs["job-preserved"] is True

        requested = ["job-preserved"]
        jobs = conn.getJobs (which_jobs="completed",
                             requested_attributes=requested)
        assert jobs[job_id] == {"job-preserved": True}
        assert requested == ["job-preserved"]

        jobs = conn.getJobs (which_jobs="completed",
                             requested_attributes=["job-id", "job-preserved"])
        assert jobs[job_id]["job-preserved"] is True
    finally:
        conn.cancelJob (job_id, purge_job=True)


if __name__ == "__main__":
    if len (sys.argv) != 2:
        sys.exit ("Usage: python3 test-getjobs.py TEST_QUEUE")
    test_get_jobs (sys.argv[1])
