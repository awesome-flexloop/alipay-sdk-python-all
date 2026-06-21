#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemDetailInfo import ItemDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderDetailInfo(AlipayModel):
    amount: Optional[str] = None
    item_detail_info_list: Optional[List[ItemDetailInfo]] = None
