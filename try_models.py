from desk.models import complaint 

good = complaint(
    complaint_id = "C101",customer_id = "SB1004", channel = "app", text = " pleases block my card now"
)
print(good)

bad = complaint(
complaint_id="C101", customer_id="SB1002", channel="fax", text="help"
)
print(bad)