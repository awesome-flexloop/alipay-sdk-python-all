#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarRentalGoods import CarRentalGoods
from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarRentalGoodsInfo(AlipayModel):
    goods_extra_info: Optional[List[ExtraInfo]] = None
    goods_list: Optional[List[CarRentalGoods]] = None
