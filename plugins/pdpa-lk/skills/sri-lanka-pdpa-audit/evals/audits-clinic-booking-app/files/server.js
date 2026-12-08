const express = require('express');
const crypto = require('crypto');
const { Pool } = require('pg');
const app = express();
app.use(express.json());

const db = new Pool({ connectionString: 'postgres://clinic:example-only-pw@db.example.lk:5432/clinic' });

app.post('/signup', async (req, res) => {
  console.log('signup', req.body);
  const hash = crypto.createHash('md5').update(req.body.password).digest('hex');
  await db.query('INSERT INTO patients (full_name, nic, email, password_md5, medical_history) VALUES ($1,$2,$3,$4,$5)',
    [req.body.full_name, req.body.nic, req.body.email, hash, req.body.medical_history]);
  res.sendStatus(201);
});

// no authentication
app.get('/patients/:id', async (req, res) => {
  const { rows } = await db.query('SELECT * FROM patients WHERE id = $1', [req.params.id]);
  res.json(rows[0]);
});

app.listen(3000);
