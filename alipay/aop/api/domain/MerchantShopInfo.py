#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantShopInfo(AlipayModel):
    audit_desc: Optional[str] = None
    merchant_pid: Optional[str] = None
    shop_no: Optional[str] = None
    shop_status: Optional[str] = None
