def convert_date(date):
  # Mapping bulan dari Indonesia ke Inggris
  month_mapping = {
    "Januari": "January", "Februari": "February", "Maret": "March",
    "April": "April", "Mei": "May", "Juni": "June",
    "Juli": "July", "Agustus": "August", "September": "September",
    "Oktober": "October", "Nopember": "November", "Desember": "December"
  }

  return month_mapping.get(date, date) if date else None
