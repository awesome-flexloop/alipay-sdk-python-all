#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsSubOrderEmploymentDigest(AlipayModel):
    close_reason: Optional[str] = None
    out_employee_id: Optional[str] = None
    policy_no: Optional[str] = None
    premium: Optional[str] = None
    sub_order_no: Optional[str] = None
    sub_order_status: Optional[str] = None
    sum_insured: Optional[str] = None
