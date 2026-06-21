#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataItemGoodsList(AlipayModel):
    desc: Optional[str] = None
    goods_list: Optional[str] = None
