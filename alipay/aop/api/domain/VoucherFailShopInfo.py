#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherFailShopInfo(AlipayModel):
    fail_message: Optional[str] = None
    fail_reasons: Optional[str] = None
    real_shop_id: Optional[str] = None
    shop_id: Optional[str] = None
