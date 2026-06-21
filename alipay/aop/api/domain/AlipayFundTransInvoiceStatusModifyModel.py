#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransInvoiceStatusModifyModel(AlipayModel):
    invoice_code: Optional[str] = None
    invoice_number: Optional[str] = None
    payer_id_type: Optional[str] = None
    payer_id_value: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
    verify: Optional[str] = None
