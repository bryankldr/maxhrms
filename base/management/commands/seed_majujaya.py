"""
Management command: seed_majujaya
----------------------------------
Seeds the MAJU JAYA retail dataset: 6 branches (Banyuwangi, Jajag, Genteng,
Srono, Kalibaru, Glenmore), departments/job positions/job roles, one work
type, one employee type, a 07:30-16:00 shift (Mon-Sat), and ~5 employees per
branch (Supervisor, 2 Kasir, Driver, Helper) = 30 employees.

Every employee gets a HorillaUser login whose username is their work email
and whose password is ``12345678``.

Idempotent: safe to re-run; existing rows are matched by natural keys.

Run:
    python manage.py seed_majujaya
"""

import datetime

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from base.models import (
    Branch,
    Company,
    Department,
    EmployeeShift,
    EmployeeShiftDay,
    EmployeeShiftSchedule,
    EmployeeType,
    JobPosition,
    JobRole,
    WorkType,
)
from employee.models import Employee, EmployeeWorkInformation
from horilla_auth.models import HorillaUser

DEFAULT_PASSWORD = "12345678"
COMPANY_NAME = "MAJU JAYA"

BRANCHES = [
    {
        "name": "Banyuwangi",
        "address": "Jl. Letjend Suprapto No. 1",
        "city": "Banyuwangi",
        "phone": "0333-000001",
    },
    {
        "name": "Jajag",
        "address": "Jl. Raya Jajag No. 12",
        "city": "Banyuwangi",
        "phone": "0333-000002",
    },
    {
        "name": "Genteng",
        "address": "Jl. Raya Genteng No. 8",
        "city": "Banyuwangi",
        "phone": "0333-000003",
    },
    {
        "name": "Srono",
        "address": "Jl. Raya Srono No. 21",
        "city": "Banyuwangi",
        "phone": "0333-000004",
    },
    {
        "name": "Kalibaru",
        "address": "Jl. Raya Kalibaru No. 5",
        "city": "Banyuwangi",
        "phone": "0333-000005",
    },
    {
        "name": "Glenmore",
        "address": "Jl. Raya Glenmore No. 17",
        "city": "Banyuwangi",
        "phone": "0333-000006",
    },
]

DEPARTMENTS = ["Operasional Toko", "Logistik & Pengiriman", "Umum & Housekeeping"]

# (job_position, department, headcount)
POSITIONS = [
    ("Kasir", "Operasional Toko", 0),
    ("Helper Toko", "Operasional Toko", 0),
    ("Supervisor Toko", "Operasional Toko", 0),
    ("Driver", "Logistik & Pengiriman", 0),
    ("Helper Logistik", "Logistik & Pengiriman", 0),
    ("Cleaning Service", "Umum & Housekeeping", 0),
]

# job_role under each position (job_role, job_position)
ROLES = [
    ("Kasir", "Kasir"),
    ("Helper", "Helper Toko"),
    ("Supervisor", "Supervisor Toko"),
    ("Driver", "Driver"),
    ("Helper Logistik", "Helper Logistik"),
    ("Cleaning Service", "Cleaning Service"),
]

SHIFT_NAME = "Reguler 07:30-16:00"
SHIFT_DAYS = [
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
]

# Per-branch roster: (first, last, gender, position_key, role_key)
# position_key/role_key resolve against POSITIONS/ROLES names above.
ROSTER = {
    "Banyuwangi": [
        ("Agus", "Saputra", "male", "Supervisor Toko", "Supervisor"),
        ("Dewi", "Lestari", "female", "Kasir", "Kasir"),
        ("Rizky", "Pratama", "male", "Kasir", "Kasir"),
        ("Budi", "Santoso", "male", "Driver", "Driver"),
        ("Siti", "Rahmawati", "female", "Helper Toko", "Helper"),
    ],
    "Jajag": [
        ("Hendra", "Wijaya", "male", "Supervisor Toko", "Supervisor"),
        ("Putri", "Amelia", "female", "Kasir", "Kasir"),
        ("Fajar", "Nugroho", "male", "Kasir", "Kasir"),
        ("Agus", "Hidayat", "male", "Driver", "Driver"),
        ("Yuni", "Astuti", "female", "Helper Toko", "Helper"),
    ],
    "Genteng": [
        ("Wahyu", "Kurniawan", "male", "Supervisor Toko", "Supervisor"),
        ("Mega", "Sari", "female", "Kasir", "Kasir"),
        ("Andi", "Firmansyah", "male", "Kasir", "Kasir"),
        ("Dedi", "Kusnadi", "male", "Driver", "Driver"),
        ("Lina", "Marlina", "female", "Helper Toko", "Helper"),
    ],
    "Srono": [
        ("Joko", "Susilo", "male", "Supervisor Toko", "Supervisor"),
        ("Ratna", "Puspita", "female", "Kasir", "Kasir"),
        ("Yoga", "Saputra", "male", "Kasir", "Kasir"),
        ("Rudi", "Hartono", "male", "Driver", "Driver"),
        ("Wulan", "Sari", "female", "Helper Toko", "Helper"),
    ],
    "Kalibaru": [
        ("Eko", "Prasetyo", "male", "Supervisor Toko", "Supervisor"),
        ("Fitri", "Handayani", "female", "Kasir", "Kasir"),
        ("Galih", "Ramadhan", "male", "Kasir", "Kasir"),
        ("Slamet", "Riyadi", "male", "Driver", "Driver"),
        ("Ani", "Wulandari", "female", "Helper Toko", "Helper"),
    ],
    "Glenmore": [
        ("Bambang", "Setiawan", "male", "Supervisor Toko", "Supervisor"),
        ("Indah", "Permata", "female", "Kasir", "Kasir"),
        ("Rangga", "Pratama", "male", "Kasir", "Kasir"),
        ("Teguh", "Wibowo", "male", "Driver", "Driver"),
        ("Dian", "Puspitasari", "female", "Helper Toko", "Helper"),
    ],
}


class Command(BaseCommand):
    help = "Seed MAJU JAYA demo dataset (6 branches, ~30 employees, 07:30-16:00 shift)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--password",
            default=DEFAULT_PASSWORD,
            help="Password assigned to every seeded employee account.",
        )

    def handle(self, *args, **options):
        password = options["password"]

        company = Company.objects.filter(company=COMPANY_NAME).first()
        if company is None:
            raise CommandError(
                f"Company '{COMPANY_NAME}' not found. Create it first "
                "(Settings > Company) or rename COMPANY_NAME in this command."
            )
        self.stdout.write(f"Company: {company} (id={company.pk})")

        # --- Master data -------------------------------------------------
        depts = {}
        for name in DEPARTMENTS:
            dept, _ = Department.objects.get_or_create(department=name)
            dept.company_id.add(company)
            depts[name] = dept

        positions = {}
        for pos_name, dept_name, headcount in POSITIONS:
            pos, _ = JobPosition.objects.get_or_create(
                job_position=pos_name,
                department_id=depts[dept_name],
            )
            pos.company_id.add(company)
            if headcount:
                pos.headcount = headcount
                pos.save(update_fields=["headcount"])
            positions[pos_name] = pos

        roles = {}
        for role_name, pos_name in ROLES:
            role, _ = JobRole.objects.get_or_create(
                job_role=role_name,
                job_position_id=positions[pos_name],
            )
            role.company_id.add(company)
            roles[(pos_name, role_name)] = role

        work_type, _ = WorkType.objects.get_or_create(work_type="Full Time")
        work_type.company_id.add(company)

        emp_type, _ = EmployeeType.objects.get_or_create(employee_type="Karyawan Tetap")
        emp_type.company_id.add(company)

        # --- Branches ----------------------------------------------------
        branches = {}
        for b in BRANCHES:
            branch, _ = Branch.objects.get_or_create(
                name=b["name"],
                company_id=company,
                defaults={
                    "address": b["address"],
                    "city": b["city"],
                    "phone": b["phone"],
                },
            )
            branches[b["name"]] = branch

        # --- Shift 07:30 - 16:00, Monday-Saturday ------------------------
        shift, _ = EmployeeShift.objects.get_or_create(
            employee_shift=SHIFT_NAME,
            defaults={"weekly_full_time": "40:00", "full_time": "200:00"},
        )
        shift.company_id.add(company)

        start = datetime.time(7, 30)
        end = datetime.time(16, 0)
        punch_out = datetime.time(16, 0)
        for day_name in SHIFT_DAYS:
            day, _ = EmployeeShiftDay.objects.get_or_create(day=day_name)
            day.company_id.add(company)
            EmployeeShiftSchedule.objects.update_or_create(
                shift_id=shift,
                day=day,
                defaults={
                    "start_time": start,
                    "end_time": end,
                    "minimum_working_hour": "08:00",
                    "is_night_shift": False,
                    "is_auto_punch_out_enabled": True,
                    "auto_punch_out_time": punch_out,
                },
            )
            shift.days.add(day)

        # --- Employees ---------------------------------------------------
        created = skipped = 0
        seq = 1
        today = timezone.localdate()
        for branch_name, people in ROSTER.items():
            branch = branches[branch_name]
            supervisor = None
            for first, last, gender, pos_name, role_name in people:
                email = f"{first}.{last}".lower().replace(" ", "") + "@majujaya.id"
                # unique email guard: append seq if a stale row exists
                base_email = email
                while Employee.objects.filter(email=email).exclude(
                    employee_work_info__branch_id=branch
                ).exists() and Employee.objects.filter(email=email).exists():
                    email = f"{base_email.split('@')[0]}{seq}@majujaya.id"
                    seq += 1
                    break

                emp = Employee.objects.filter(email=email).first()
                if emp is None:
                    dob_year = today.year - (25 + (seq % 20))
                    emp = Employee.objects.create(
                        employee_first_name=first,
                        employee_last_name=last,
                        email=email,
                        phone=f"0812{seq:08d}",
                        gender=gender,
                        marital_status="single",
                        dob=datetime.date(dob_year, 1 + (seq % 12), 1 + (seq % 28)),
                        city="Banyuwangi",
                        country="Indonesia",
                        is_active=True,
                    )
                    created += 1
                else:
                    skipped += 1

                # Employee.save() auto-creates HorillaUser (random password)
                # and EmployeeWorkInformation; enforce the shared password.
                user = emp.employee_user_id
                if user is not None:
                    user.set_password(password)
                    user.is_active = True
                    user.save()

                ewi, _ = EmployeeWorkInformation.objects.update_or_create(
                    employee_id=emp,
                    defaults={
                        "department_id": positions[pos_name].department_id,
                        "job_position_id": positions[pos_name],
                        "job_role_id": roles.get((pos_name, role_name)),
                        "shift_id": shift,
                        "work_type_id": work_type,
                        "employee_type_id": emp_type,
                        "company_id": company,
                        "branch_id": branch,
                        "location": branch_name,
                        "email": email,
                        "reporting_manager_id": supervisor,
                    },
                )
                # supervisor manages the rest of the branch (not themselves)
                if pos_name == "Supervisor Toko" and supervisor is None:
                    supervisor = emp
                    ewi.reporting_manager_id = None
                    ewi.save(update_fields=["reporting_manager_id"])
                elif supervisor is not None and ewi.reporting_manager_id is None:
                    ewi.reporting_manager_id = supervisor
                    ewi.save(update_fields=["reporting_manager_id"])
                seq += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Done. Employees created={created}, already existed={skipped}. "
                f"Password for all seeded logins: {password}"
            )
        )
        self.stdout.write(
            "Branches: " + ", ".join(branches.keys())
        )
