"""
Name: Rayyan Saiyad
Date: 2026-12-11
Shop: Smart Stationery
"""

notebook_qty = 5
notebook_rate = 62

pen_box_qty = 2
pen_box_rate = 148

file_qty = 1
file_rate = 165

# Calculate notebook amount
print("Notebook amount:", notebook_qty * notebook_rate)

# Calculate pen box amount
print("Pen box amount:", pen_box_qty * pen_box_rate)

# Calculate file amount
print("File amount:", file_qty * file_rate)


subtotal = (notebook_qty * notebook_rate) + (pen_box_qty * pen_box_rate) + (file_qty * file_rate)
print("Subtotal:", subtotal)

discount_rate = 0.05
discount_amount = subtotal * discount_rate
print("Discount amount:", discount_amount)

gst_rate = 0.05
gst_amount = (subtotal - discount_amount) * gst_rate
print("GST amount:", gst_amount)

final_bill = subtotal - discount_amount + gst_amount
print("Final bill:", final_bill)

notebook_rate = 64
subtotal = (notebook_qty * notebook_rate) + (pen_box_qty * pen_box_rate) + (file_qty * file_rate)
discount_amount = subtotal * discount_rate
gst_amount = (subtotal - discount_amount) * gst_rate
final_bill = subtotal - discount_amount + gst_amount
print("Updated final bill:", final_bill)

bill_status = 0
print("Bill status:", bill_status)
bill_status = "PAID"
print("Updated bill status:", bill_status)