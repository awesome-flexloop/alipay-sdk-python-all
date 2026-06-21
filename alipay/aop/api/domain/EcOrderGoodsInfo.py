#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcOrderExtInfo import EcOrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcOrderGoodsInfo(AlipayModel):
    ext_info: Optional[List[EcOrderExtInfo]] = None
    goods_name: Optional[str] = None
