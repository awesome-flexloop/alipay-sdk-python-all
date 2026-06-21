#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceMailInfoOrderDTO(AlipayModel):
    invoice_ids: Optional[str] = None
    invoice_mail_date: Optional[str] = None
    mail_company_name: Optional[str] = None
    mail_reason: Optional[str] = None
    mail_type: Optional[str] = None
    operator: Optional[str] = None
    recipient_address: Optional[str] = None
    recipient_name: Optional[str] = None
    recipient_phone_number: Optional[str] = None
    sender_address: Optional[str] = None
    sender_name: Optional[str] = None
    sender_phone_number: Optional[str] = None
    tracking_number: Optional[str] = None
