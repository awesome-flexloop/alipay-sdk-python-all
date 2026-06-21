#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MrchCashierInfo(AlipayModel):
    cashier_id: Optional[str] = None
    cashier_name: Optional[str] = None
    phone_no: Optional[str] = None
    shop_id: Optional[str] = None
