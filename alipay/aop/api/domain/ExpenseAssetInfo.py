#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseAssetInfo(AlipayModel):
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    employee_id: Optional[str] = None
    employee_open_id: Optional[str] = None
    pay_biz_type: Optional[str] = None
    peer_pay_amount: Optional[str] = None
    refund_id: Optional[str] = None
