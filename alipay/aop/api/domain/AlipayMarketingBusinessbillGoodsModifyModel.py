#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBusinessbillGoodsModifyModel(AlipayModel):
    activity_scene: Optional[str] = None
    category: Optional[str] = None
    energy_efficiency_level: Optional[str] = None
    goods_id: Optional[str] = None
    goods_model_number: Optional[str] = None
    goods_title: Optional[str] = None
    open_id: Optional[str] = None
    price: Optional[str] = None
    sub_category: Optional[str] = None
    user_id: Optional[str] = None
