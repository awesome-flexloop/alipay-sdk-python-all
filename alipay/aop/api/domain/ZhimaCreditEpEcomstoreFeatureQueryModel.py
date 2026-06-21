#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpEcomstoreFeatureQueryModel(AlipayModel):
    platform_id: Optional[str] = None
    product_code: Optional[str] = None
    store_id: Optional[str] = None
