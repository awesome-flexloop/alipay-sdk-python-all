#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandInfoVO(AlipayModel):
    item_brand_id: Optional[str] = None
    item_brand_name: Optional[str] = None
