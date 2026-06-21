#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopMerchantInfo(AlipayModel):
    isv_mid: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    sign_mode: Optional[str] = None
    smid: Optional[str] = None
