#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarRentalMerchantInfo(AlipayModel):
    brand_name: Optional[str] = None
    merchant_contact: Optional[str] = None
    pid: Optional[str] = None
    smid: Optional[str] = None
