#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleMerchantInfo(AlipayModel):
    merchant_logo_url: Optional[str] = None
    merchant_name: Optional[str] = None
