#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseShopLicenseInfo(AlipayModel):
    expire_time: Optional[str] = None
    license_name: Optional[str] = None
    license_no: Optional[str] = None
    license_pic: Optional[str] = None
