#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceApplyDTO(AlipayModel):
    apply_amount: Optional[str] = None
    apply_id: Optional[str] = None
    batch_id: Optional[str] = None
    gmt_biz_end: Optional[str] = None
    gmt_biz_start: Optional[str] = None
    invoice_kind: Optional[str] = None
    invoice_type: Optional[str] = None
    payee_register_no: Optional[str] = None
    payer_address: Optional[str] = None
    payer_bank_account_id: Optional[str] = None
    payer_bank_name: Optional[str] = None
    payer_email: Optional[str] = None
    payer_name: Optional[str] = None
    payer_phone: Optional[str] = None
    payer_register_no: Optional[str] = None
    recieve_mobile: Optional[str] = None
