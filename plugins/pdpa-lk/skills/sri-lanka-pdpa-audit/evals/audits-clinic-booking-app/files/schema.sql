CREATE TABLE patients (
  id serial PRIMARY KEY,
  full_name text,
  nic text,
  date_of_birth date,
  guardian_name text,
  phone_number text,
  email text,
  password_md5 text,
  religion text,
  blood_group text,
  medical_history text,
  marketing boolean DEFAULT true,
  deleted_at timestamp
);
