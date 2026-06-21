#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsGreenenergyDepositModel(AlipayModel):
    open_id: Optional[str] = None
    order_status: Optional[str] = None
    out_order_id: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_partner_id: Optional[str] = None
    user_id: Optional[str] = None
