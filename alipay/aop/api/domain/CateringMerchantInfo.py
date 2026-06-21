#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringMerchantInfo(AlipayModel):
    brand_name: Optional[str] = None
    merchant_logo: Optional[str] = None
    pid: Optional[str] = None
    smid: Optional[str] = None
