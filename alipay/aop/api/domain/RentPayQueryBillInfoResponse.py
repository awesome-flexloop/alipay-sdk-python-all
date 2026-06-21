#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPayQueryBillInfoResponse(AlipayModel):
    accfund_result: Optional[str] = None
    application_date: Optional[str] = None
    cert_num: Optional[str] = None
    cert_type: Optional[str] = None
    draw_interest: Optional[str] = None
    draw_item: Optional[str] = None
    draw_principal: Optional[str] = None
    payment_date: Optional[str] = None
    payment_state: Optional[str] = None
    principal_interest_total: Optional[str] = None
    recipient_bank_code: Optional[str] = None
    recipient_bank_num: Optional[str] = None
    recipient_bank_username: Optional[str] = None
    user_name: Optional[str] = None
    user_record_no: Optional[str] = None
