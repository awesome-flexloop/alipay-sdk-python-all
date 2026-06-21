#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnvironmentalDTO import EnvironmentalDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderGoodDTO(AlipayModel):
    environmental_list: Optional[List[EnvironmentalDTO]] = None
    goods_id: Optional[str] = None
