#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPaymentCodeGetModel(AlipayModel):
    medical_code: Optional[str] = None
    org_no: Optional[str] = None
    out_request_no: Optional[str] = None
