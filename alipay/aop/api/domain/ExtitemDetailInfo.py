#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsComponent import GoodsComponent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtitemDetailInfo(AlipayModel):
    extitem_id: Optional[str] = None
    extitem_name: Optional[str] = None
    goods_component_list: Optional[List[GoodsComponent]] = None
