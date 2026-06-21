#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayForPrivilegeRechargeCardUseLog(AlipayModel):
    amount: Optional[str] = None
    benefit: Optional[str] = None
    biz_date: Optional[str] = None
    biz_type: Optional[str] = None
    order_id: Optional[str] = None
    principal: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
