#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutputInvoiceRedApplyVO(AlipayModel):
    blue_invoice_code: Optional[str] = None
    blue_invoice_no: Optional[str] = None
    invoice_material: Optional[str] = None
    invoice_type: Optional[str] = None
    operator: Optional[str] = None
    red_amt: Optional[str] = None
    red_invalid_reason_type: Optional[str] = None
    red_notice_no: Optional[str] = None
    red_reason: Optional[str] = None
