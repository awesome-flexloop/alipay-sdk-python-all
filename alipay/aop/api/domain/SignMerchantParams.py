#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignMerchantParams(AlipayModel):
    sub_merchant_id: Optional[str] = None
    sub_merchant_name: Optional[str] = None
    sub_merchant_service_description: Optional[str] = None
    sub_merchant_service_name: Optional[str] = None
