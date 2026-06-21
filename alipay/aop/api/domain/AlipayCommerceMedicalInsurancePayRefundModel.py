#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsurancePayRefundModel(AlipayModel):
    apply_no: Optional[str] = None
    biz_type: Optional[str] = None
    claim_order_no: Optional[str] = None
    open_id: Optional[str] = None
    out_pay_order_no: Optional[str] = None
    source: Optional[str] = None
    title: Optional[str] = None
    total_amount: Optional[str] = None
    user_id: Optional[str] = None
