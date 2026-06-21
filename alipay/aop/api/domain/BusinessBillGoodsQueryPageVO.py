#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessBillGoodsQueryPageVO(AlipayModel):
    category: Optional[str] = None
    energy_efficiency_level: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    goods_code: Optional[str] = None
    goods_model_number: Optional[str] = None
    goods_title: Optional[str] = None
    id: Optional[str] = None
    price: Optional[str] = None
    sub_category: Optional[str] = None
