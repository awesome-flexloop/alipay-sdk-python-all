#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.domain.Goods import Goods
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringGoodsInfo(AlipayModel):
    goods_extra_info: Optional[List[ExtraInfo]] = None
    goods_list: Optional[List[Goods]] = None
