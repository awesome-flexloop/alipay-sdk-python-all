#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertificateSubmitResonse(AlipayModel):
    card_id: Optional[str] = None
    deduction_order_id: Optional[str] = None
    desc: Optional[str] = None
    serial_no: Optional[str] = None
    success: Optional[str] = None
