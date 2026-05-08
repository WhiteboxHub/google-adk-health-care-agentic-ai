from mcp.schemas import (
    AppointmentBookingSchema, AppointmentCancellationSchema,
    AppointmentReschedulingSchema, AppointmentListSchema, AppointmentGenericSchema,
    BillingInquirySchema, PaymentProcessingSchema, BillingDisputeSchema, CustomerHistorySchema,
    ClaimSubmissionSchema, ClaimGenericSchema, ClaimPolicySchema, ClaimDisputeSchema, ClaimPaymentSchema
)

# Import internal ADK tools
from app.tools.appointment_tools import appointment_tools
from app.tools.billing_tools import billing_tools
from app.tools.claims_tools import claims_tools
from app.core.logging import get_logger

logger = get_logger(__name__, log_file="logs/mcp_server.log")

# -------------------------------------------------------------------
# Appointment Bridges
# -------------------------------------------------------------------
def mcp_appointment_booking(params: AppointmentBookingSchema) -> str:
    try:
        return appointment_tools.appointment_booking(
            doctor_name=params.doctor_name,
            date=params.date,
            time=params.time,
            patient_id=params.patient_id
        )
    except Exception as e:
        logger.error(f"Error in mcp_appointment_booking: {e}")
        return f"Error booking appointment: {e}"

def mcp_appointment_cancellation(params: AppointmentCancellationSchema) -> str:
    try:
        return appointment_tools.appointment_cancellation(
            doctor_name=params.doctor_name,
            date=params.date,
            time=params.time
        )
    except Exception as e:
        logger.error(f"Error in mcp_appointment_cancellation: {e}")
        return f"Error cancelling appointment: {e}"

def mcp_appointment_rescheduling(params: AppointmentReschedulingSchema) -> str:
    try:
        return appointment_tools.appointment_rescheduling(
            doctor_name=params.doctor_name,
            date=params.date,
            time=params.time
        )
    except Exception as e:
        logger.error(f"Error in mcp_appointment_rescheduling: {e}")
        return f"Error rescheduling appointment: {e}"

def mcp_appointment_confirmation(params: AppointmentGenericSchema) -> str:
    try:
        return appointment_tools.appointment_confirmation(
            doctor_name=params.doctor_name,
            date=params.date,
            time=params.time
        )
    except Exception as e:
        logger.error(f"Error in mcp_appointment_confirmation: {e}")
        return f"Error confirming appointment: {e}"

def mcp_appointment_reminder(params: AppointmentGenericSchema) -> str:
    try:
        return appointment_tools.appointment_reminder(
            doctor_name=params.doctor_name,
            date=params.date,
            time=params.time
        )
    except Exception as e:
        logger.error(f"Error in mcp_appointment_reminder: {e}")
        return f"Error sending appointment reminder: {e}"

def mcp_appointment_list(params: AppointmentListSchema) -> str:
    try:
        return appointment_tools.appointment_list(
            doctor_name=params.doctor_name
        )
    except Exception as e:
        logger.error(f"Error in mcp_appointment_list: {e}")
        return f"Error retrieving appointment list: {e}"

# -------------------------------------------------------------------
# Billing Bridges
# -------------------------------------------------------------------
def mcp_billing_inquiry(params: BillingInquirySchema) -> str:
    try:
        return billing_tools.billing_inquiry(bill_number=params.bill_number)
    except Exception as e:
        logger.error(f"Error in mcp_billing_inquiry: {e}")
        return f"Error with billing inquiry: {e}"

def mcp_payment_processing(params: PaymentProcessingSchema) -> str:
    try:
        return billing_tools.payment_processing(
            bill_number=params.bill_number,
            amount=params.amount
        )
    except Exception as e:
        logger.error(f"Error in mcp_payment_processing: {e}")
        return f"Error processing payment: {e}"

def mcp_billing_dispute(params: BillingDisputeSchema) -> str:
    try:
        return billing_tools.billing_dispute(
            bill_number=params.bill_number,
            reason=params.reason
        )
    except Exception as e:
        logger.error(f"Error in mcp_billing_dispute: {e}")
        return f"Error filing billing dispute: {e}"

def mcp_billing_history(params: CustomerHistorySchema) -> str:
    try:
        return billing_tools.billing_history(customer_id=params.customer_id)
    except Exception as e:
        logger.error(f"Error in mcp_billing_history: {e}")
        return f"Error retrieving billing history: {e}"

def mcp_billing_summary(params: CustomerHistorySchema) -> str:
    try:
        return billing_tools.billing_summary(customer_id=params.customer_id)
    except Exception as e:
        logger.error(f"Error in mcp_billing_summary: {e}")
        return f"Error retrieving billing summary: {e}"

# -------------------------------------------------------------------
# Claims Bridges
# -------------------------------------------------------------------
def mcp_claim_submission(params: ClaimSubmissionSchema) -> str:
    try:
        return claims_tools.claim_submission(
            policy_number=params.policy_number,
            claim_details=params.claim_details
        )
    except Exception as e:
        logger.error(f"Error in mcp_claim_submission: {e}")
        return f"Error submitting claim: {e}"

def mcp_claim_status(params: ClaimGenericSchema) -> str:
    try:
        return claims_tools.claim_status(claim_number=params.claim_number)
    except Exception as e:
        logger.error(f"Error in mcp_claim_status: {e}")
        return f"Error checking claim status: {e}"

def mcp_claim_history(params: ClaimPolicySchema) -> str:
    try:
        return claims_tools.claim_history(policy_number=params.policy_number)
    except Exception as e:
        logger.error(f"Error in mcp_claim_history: {e}")
        return f"Error retrieving claim history: {e}"

def mcp_claim_dispute(params: ClaimDisputeSchema) -> str:
    try:
        return claims_tools.claim_dispute(
            claim_number=params.claim_number,
            reason=params.reason
        )
    except Exception as e:
        logger.error(f"Error in mcp_claim_dispute: {e}")
        return f"Error filing claim dispute: {e}"

def mcp_claim_payment(params: ClaimPaymentSchema) -> str:
    try:
        return claims_tools.claim_payment(
            claim_number=params.claim_number,
            amount=params.amount
        )
    except Exception as e:
        logger.error(f"Error in mcp_claim_payment: {e}")
        return f"Error processing claim payment: {e}"
