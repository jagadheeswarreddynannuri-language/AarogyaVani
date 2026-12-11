import logging
import random
from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.user import User, PatientProfile, DoctorProfile

logger = logging.getLogger(__name__)

SPECIALTIES = [
    "General Physician", "Dermatologist", "Cardiologist", "Pulmonologist",
    "Gastroenterologist", "Neurologist", "Orthopedist", "ENT Specialist",
    "Gynecologist", "Pediatrician", "Endocrinologist", "Ophthalmologist",
    "Psychiatrist", "Infectious Disease Specialist", "Rheumatologist",
]

CITIES = ["Hyderabad", "Delhi", "Mumbai", "Bangalore", "Chennai"]
HOSPITALS = ["Apollo Hospitals", "Fortis Hospital", "Max Super Speciality", "AIIMS", "Care Hospitals"]
FIRST_NAMES = ["Amit", "Sneha", "Rahul", "Priya", "Vikram", "Anjali", "Rohan", "Neha", "Arjun", "Pooja", "Suresh", "Kavita", "Ramesh", "Deepa", "Sanjay"]
LAST_NAMES = ["Sharma", "Verma", "Patel", "Reddy", "Rao", "Singh", "Kumar", "Gupta", "Das", "Joshi", "Deshmukh", "Menon", "Iyer", "Nair"]


def seed_demo_data_if_empty() -> None:
    """Populate demo patient, admin, and doctor profiles when starting with an empty DB."""
    db = SessionLocal()
    try:
        if db.query(User).count() > 0:
            return

        rng = random.Random(42)

        patient = User(
            email="patient@demo.com",
            hashed_password=hash_password("DemoPass123!"),
            role="patient",
            full_name="Demo Patient",
            phone="9999999999",
            preferred_language="eng",
            is_active=True,
        )
        db.add(patient)
        db.flush()
        db.add(
            PatientProfile(
                user_id=patient.id,
                date_of_birth="1990-01-01",
                gender="Male",
                blood_group="O+",
                height_cm=172.0,
                weight_kg=70.0,
                emergency_contact_name="Emergency Contact",
                emergency_contact_phone="9999999998",
            )
        )

        admin = User(
            email="admin@demo.com",
            hashed_password=hash_password("DemoPass123!"),
            role="admin",
            full_name="Demo Admin",
            phone="7777777777",
            preferred_language="eng",
            is_active=True,
        )
        db.add(admin)

        doc_count = 0
        for specialty in SPECIALTIES:
            for _ in range(4):
                doc_count += 1
                fname = rng.choice(FIRST_NAMES)
                lname = rng.choice(LAST_NAMES)
                doc = User(
                    email=f"dr.{fname.lower()}.{lname.lower()}{doc_count}@demo.com",
                    hashed_password=hash_password("DemoPass123!"),
                    role="doctor",
                    full_name=f"Dr. {fname} {lname}",
                    phone=f"9876543{doc_count:03d}",
                    preferred_language=rng.choice(["eng", "tel", "hin"]),
                    is_active=True,
                )
                db.add(doc)
                db.flush()
                db.add(
                    DoctorProfile(
                        user_id=doc.id,
                        specialization=specialty,
                        license_number=f"MED{2000 + doc_count:04d}",
                        experience_years=rng.randint(2, 25),
                        languages_spoken=["eng", rng.choice(["tel", "hin"])],
                        consultation_fee=float(rng.choice([500, 800, 1000, 1500])),
                        is_available=True,
                        bio=f"Experienced {specialty} committed to excellent patient care.",
                        hospital_clinic=rng.choice(HOSPITALS),
                        city=rng.choice(CITIES),
                        consultation_type=rng.choice(["online", "in-person", "both"]),
                        available_days=["Mon", "Tue", "Wed", "Thu", "Fri"],
                        available_time_slots=["10:00 AM", "11:00 AM", "02:00 PM", "04:00 PM"],
                        rating=round(rng.uniform(3.8, 5.0), 1),
                    )
                )

        db.commit()
        logger.info("Seeded initial demo users and %d doctors.", doc_count)
    except Exception:
        db.rollback()
        logger.exception("Failed to seed initial demo data")
    finally:
        db.close()
