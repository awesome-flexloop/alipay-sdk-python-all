#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityGoodsInfo(AlipayModel):
    goods_id: Optional[str] = None
    goods_use_type: Optional[str] = None
