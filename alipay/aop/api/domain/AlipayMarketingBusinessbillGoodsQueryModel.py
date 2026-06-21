#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBusinessbillGoodsQueryModel(AlipayModel):
    activity_scene: Optional[str] = None
    goods_code: Optional[str] = None
    goods_model_number: Optional[str] = None
    goods_title: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    user_id: Optional[str] = None
