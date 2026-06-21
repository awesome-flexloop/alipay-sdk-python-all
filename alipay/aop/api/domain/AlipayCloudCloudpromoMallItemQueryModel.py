#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMallItemQueryModel(AlipayModel):
    product_id: Optional[str] = None
    purchaser_id: Optional[str] = None
