#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Shop import Shop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubShopInfo(AlipayModel):
    shop_list: Optional[List[Shop]] = None
