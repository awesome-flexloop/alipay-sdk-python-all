#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PreOrderExtInfo(AlipayModel):
    brand_id: Optional[str] = None
    brand_name: Optional[str] = None
    channel: Optional[str] = None
    order_feature: Optional[str] = None
