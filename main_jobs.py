from class_jobs import Internship, PartTimeJob


def display_jobs(job_list):
    """Use polymorphism to display every type of job in the same loop."""
    for number, job in enumerate(job_list, start=1):
        print(f"\n--- Job {number}: {job} ---")
        job.display_summary()


def main():
    part_time = PartTimeJob("Lucky Landscaping", "Columbia", "SC", 18, 25)
    internship = Internship("Palmetto Citizens", "Irmo", "SC", 16, "Yes")
    jobs = [part_time, internship]


    print("This program shows part-time job and internship opportunities.")

    while True:
        print("\n1. View all jobs")
        print("2. View one job")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            display_jobs(jobs)
        elif choice == "2":
            job_number = input("Enter a job number (1-2): ").strip()
            if job_number in {"1", "2"}:
                selected_job = jobs[int(job_number) - 1]
                print(f"\n--- {selected_job} ---")
                selected_job.display_summary()
            else:
                print("Please enter 1 or 2.")
        elif choice == "3":
            print("Thank you for using the Job Opportunity Viewer.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
