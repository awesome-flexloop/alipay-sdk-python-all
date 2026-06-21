#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleStdOrderMerchantInfoVO(AlipayModel):
    merchant_logo: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_phone: Optional[str] = None
