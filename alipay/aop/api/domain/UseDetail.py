#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenifitGoodsInfo import BenifitGoodsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UseDetail(AlipayModel):
    actual_amount: Optional[str] = None
    amount: Optional[str] = None
    date: Optional[str] = None
    goods_info: Optional[BenifitGoodsInfo] = None
