#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoteItemModel(AlipayModel):
    brand_name: Optional[str] = None
    merchant_name: Optional[str] = None
    voucher_name: Optional[str] = None
