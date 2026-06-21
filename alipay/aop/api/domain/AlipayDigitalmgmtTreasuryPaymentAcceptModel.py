#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtTreasuryPaymentAcceptModel(AlipayModel):
    active_or_passive: Optional[str] = None
    bank_code: Optional[str] = None
    biz_ref_no: Optional[str] = None
    branch_code: Optional[str] = None
    charge_bearer: Optional[str] = None
    creator: Optional[str] = None
    creditor_account_inner_type: Optional[str] = None
    creditor_account_name: Optional[str] = None
    creditor_account_no: Optional[str] = None
    creditor_address: Optional[str] = None
    creditor_bic: Optional[str] = None
    creditor_contact_email: Optional[str] = None
    creditor_contact_name: Optional[str] = None
    creditor_contact_phone_number: Optional[str] = None
    creditor_country: Optional[str] = None
    creditor_currency: Optional[str] = None
    creditor_fin_inst_id: Optional[str] = None
    creditor_iban: Optional[str] = None
    creditor_inst_abbr: Optional[str] = None
    creditor_inst_city: Optional[str] = None
    creditor_inst_country_code: Optional[str] = None
    creditor_inst_name: Optional[str] = None
    creditor_inst_province: Optional[str] = None
    creditor_post_code: Optional[str] = None
    creditor_town_name: Optional[str] = None
    creditor_type: Optional[str] = None
    debtor_fin_inst_id: Optional[str] = None
    event_code: Optional[str] = None
    expect_payment_date: Optional[str] = None
    open_api_bop_transaction_code: Optional[str] = None
    open_api_bop_transaction_code_remark: Optional[str] = None
    open_api_instructed_amount: Optional[str] = None
    open_api_instructed_amount_currency_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    payment_purpose: Optional[str] = None
    product_code: Optional[str] = None
    source: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    trans_direction: Optional[str] = None
    transmitting_bank: Optional[str] = None
    unstructured: Optional[str] = None
