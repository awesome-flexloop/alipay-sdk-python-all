#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryIntactChargeInfo(AlipayModel):
    actual_amount: Optional[str] = None
    bill_type: Optional[str] = None
    gmt_pay: Optional[str] = None
    is_refund: Optional[str] = None
    out_biz_no: Optional[str] = None
    plan_amount: Optional[str] = None
    product_name: Optional[str] = None
    service_target: Optional[str] = None
    service_type: Optional[str] = None
    status: Optional[str] = None
    target_account_no: Optional[str] = None
    target_user_id: Optional[str] = None
