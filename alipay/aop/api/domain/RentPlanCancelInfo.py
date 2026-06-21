#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPlanCancelInfo(AlipayModel):
    cancel_start_installment_no: Optional[str] = None
    reason_code: Optional[str] = None
    reason_desc: Optional[str] = None
