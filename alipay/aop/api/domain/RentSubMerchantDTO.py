#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentSubMerchantDTO(AlipayModel):
    merchant_id: Optional[str] = None
    merchant_openid: Optional[str] = None
    merchant_type: Optional[str] = None
