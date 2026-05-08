import os
import sys

# Ensure the root of the project is in the internal path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastmcp import FastMCP

# Import schemas for strict typing enforced automatically by FastMCP
from mcp.schemas import (
    AppointmentBookingSchema, AppointmentCancellationSchema,
    AppointmentReschedulingSchema, AppointmentListSchema, AppointmentGenericSchema,
    BillingInquirySchema, PaymentProcessingSchema, BillingDisputeSchema, CustomerHistorySchema,
    ClaimSubmissionSchema, ClaimGenericSchema, ClaimPolicySchema, ClaimDisputeSchema, ClaimPaymentSchema
)

# Import the bridge functions which contain explicit error handling
from mcp.tools import (
    mcp_appointment_booking, mcp_appointment_cancellation,
    mcp_appointment_rescheduling, mcp_appointment_confirmation,
    mcp_appointment_reminder, mcp_appointment_list,
    mcp_billing_inquiry, mcp_payment_processing,
    mcp_billing_dispute, mcp_billing_history,
    mcp_billing_summary, mcp_claim_submission,
    mcp_claim_status, mcp_claim_history,
    mcp_claim_dispute, mcp_claim_payment
)

# Initialize the FastMCP server
mcp = FastMCP("Google_ADK_Healthcare_Agents")

# -------------------------------------------------------------------
# Appointment Tools
# -------------------------------------------------------------------
@mcp.tool(name="book_appointment", description="Books an appointment with the specified doctor on a given date/time.")
def book_appointment(params: AppointmentBookingSchema) -> str:
    return mcp_appointment_booking(params)

@mcp.tool(name="cancel_appointment", description="Cancels an existing appointment.")
def cancel_appointment(params: AppointmentCancellationSchema) -> str:
    return mcp_appointment_cancellation(params)

@mcp.tool(name="reschedule_appointment", description="Reschedules an existing appointment to a new date and time.")
def reschedule_appointment(params: AppointmentReschedulingSchema) -> str:
    return mcp_appointment_rescheduling(params)

@mcp.tool(name="confirm_appointment", description="Confirms a scheduled appointment.")
def confirm_appointment(params: AppointmentGenericSchema) -> str:
    return mcp_appointment_confirmation(params)

@mcp.tool(name="send_appointment_reminder", description="Sends a reminder for an appointment with a specified doctor.")
def send_appointment_reminder(params: AppointmentGenericSchema) -> str:
    return mcp_appointment_reminder(params)

@mcp.tool(name="list_appointments", description="Lists all upcoming or registered appointments for a specific doctor.")
def list_appointments(params: AppointmentListSchema) -> str:
    return mcp_appointment_list(params)


# -------------------------------------------------------------------
# Billing Tools
# -------------------------------------------------------------------
@mcp.tool(name="billing_inquiry", description="Retrieves billing information based on a bill number.")
def billing_inquiry(params: BillingInquirySchema) -> str:
    return mcp_billing_inquiry(params)

@mcp.tool(name="process_payment", description="Processes a payment for a specific bill.")
def process_payment(params: PaymentProcessingSchema) -> str:
    return mcp_payment_processing(params)

@mcp.tool(name="dispute_bill", description="Disputes a bill providing a specific reason.")
def dispute_bill(params: BillingDisputeSchema) -> str:
    return mcp_billing_dispute(params)

@mcp.tool(name="get_billing_history", description="Retrieves the full billing history for a given customer ID.")
def get_billing_history(params: CustomerHistorySchema) -> str:
    return mcp_billing_history(params)

@mcp.tool(name="get_billing_summary", description="Retrieves the billing summary for a specific customer ID.")
def get_billing_summary(params: CustomerHistorySchema) -> str:
    return mcp_billing_summary(params)


# -------------------------------------------------------------------
# Claims Tools
# -------------------------------------------------------------------
@mcp.tool(name="submit_claim", description="Submits a new insurance claim with the specific policy and details.")
def submit_claim(params: ClaimSubmissionSchema) -> str:
    return mcp_claim_submission(params)

@mcp.tool(name="check_claim_status", description="Checks the real-time status of a submitted claim.")
def check_claim_status(params: ClaimGenericSchema) -> str:
    return mcp_claim_status(params)

@mcp.tool(name="get_claim_history", description="Retrieves the history of all claims associated with a given policy number.")
def get_claim_history(params: ClaimPolicySchema) -> str:
    return mcp_claim_history(params)

@mcp.tool(name="dispute_claim", description="Disputes a claim result or component using an explicit reason.")
def dispute_claim(params: ClaimDisputeSchema) -> str:
    return mcp_claim_dispute(params)

@mcp.tool(name="process_claim_payment", description="Processes a payment outbound associated to a valid claim.")
def process_claim_payment(params: ClaimPaymentSchema) -> str:
    return mcp_claim_payment(params)


if __name__ == "__main__":
    # Provides stdio access out-of-the-box when running `python server.py`
    # Default is stdio.
    mcp.run()
