#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupFundUserBill(AlipayModel):
    actual_amount: Optional[str] = None
    amount: Optional[str] = None
    batch_no: Optional[str] = None
    batch_status: Optional[str] = None
    bill_no: Optional[str] = None
    bill_type: Optional[str] = None
    status: Optional[str] = None
    timeout: Optional[str] = None
    user_id: Optional[str] = None
