def mark_bill_paid(bill):
    bill.status = 'PAID'
    bill.save()

    table = bill.table
    table.status = 'AVAILABLE'
    table.save()
