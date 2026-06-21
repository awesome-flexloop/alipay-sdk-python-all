#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoadInfoNode import LoadInfoNode
from alipay.aop.api.domain.PriceInfoNode import PriceInfoNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BidResult(AlipayModel):
    bid_adjustment: Optional[List[LoadInfoNode]] = None
    bid_load: Optional[List[LoadInfoNode]] = None
    bid_price: Optional[List[PriceInfoNode]] = None
