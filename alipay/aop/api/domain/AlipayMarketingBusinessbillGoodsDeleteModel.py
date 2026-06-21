#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBusinessbillGoodsDeleteModel(AlipayModel):
    activity_scene: Optional[str] = None
    goods_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
