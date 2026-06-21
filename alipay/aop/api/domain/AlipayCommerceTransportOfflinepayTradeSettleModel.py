#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayOfflineTrade import AlipayOfflineTrade
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportOfflinepayTradeSettleModel(AlipayModel):
    trade_list: Optional[List[AlipayOfflineTrade]] = None
