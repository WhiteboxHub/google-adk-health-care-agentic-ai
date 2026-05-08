from pydantic import BaseModel, Field
from datetime import date as DateType, time as TimeType
from typing import Optional

# -------------------------------------------------------------------
# Appointment Schemas
# -------------------------------------------------------------------
class AppointmentBookingSchema(BaseModel):
    doctor_name: str = Field(..., description="The name of the doctor.")
    date: DateType = Field(..., description="The date of the appointment in YYYY-MM-DD format.")
    time: TimeType = Field(..., description="The time of the appointment in HH:MM format.")
    patient_id: str = Field(..., description="The unique identifier for the patient.")

class AppointmentCancellationSchema(BaseModel):
    doctor_name: str = Field(..., description="The name of the doctor.")
    date: str = Field(..., description="The date of the appointment.")
    time: str = Field(..., description="The time of the appointment.")

class AppointmentReschedulingSchema(BaseModel):
    doctor_name: str = Field(..., description="The name of the doctor.")
    date: str = Field(..., description="The new date for the appointment.")
    time: str = Field(..., description="The new time for the appointment.")

class AppointmentListSchema(BaseModel):
    doctor_name: str = Field(..., description="The name of the doctor to list appointments for.")

class AppointmentGenericSchema(BaseModel):
    doctor_name: str = Field(..., description="The name of the doctor.")
    date: str = Field(..., description="The date of the appointment.")
    time: str = Field(..., description="The time of the appointment.")

# -------------------------------------------------------------------
# Billing Schemas
# -------------------------------------------------------------------
class BillingInquirySchema(BaseModel):
    bill_number: str = Field(..., description="The bill number to inquire about.")

class PaymentProcessingSchema(BaseModel):
    bill_number: str = Field(..., description="The bill number being paid.")
    amount: float = Field(..., description="The amount to be paid.")

class BillingDisputeSchema(BaseModel):
    bill_number: str = Field(..., description="The bill number being disputed.")
    reason: str = Field(..., description="The reason for the dispute.")

class CustomerHistorySchema(BaseModel):
    customer_id: str = Field(..., description="The unique customer ID.")

# -------------------------------------------------------------------
# Claims Schemas
# -------------------------------------------------------------------
class ClaimSubmissionSchema(BaseModel):
    policy_number: str = Field(..., description="The policy number.")
    claim_details: str = Field(..., description="The details describing the claim.")

class ClaimGenericSchema(BaseModel):
    claim_number: str = Field(..., description="The claim number.")

class ClaimPolicySchema(BaseModel):
    policy_number: str = Field(..., description="The policy number.")

class ClaimDisputeSchema(BaseModel):
    claim_number: str = Field(..., description="The claim number being disputed.")
    reason: str = Field(..., description="The reason for the dispute.")

class ClaimPaymentSchema(BaseModel):
    claim_number: str = Field(..., description="The claim number.")
    amount: float = Field(..., description="The payment amount.")
