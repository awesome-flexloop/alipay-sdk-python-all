#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExpenseMerchantInfo(AlipayModel):
    merchant_name: Optional[str] = None
    pid: Optional[str] = None
    role_id: Optional[str] = None
    role_type: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
