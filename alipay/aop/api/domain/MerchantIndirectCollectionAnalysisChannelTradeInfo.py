#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantIndirectCollectionAnalysisChannelTradeInfo(AlipayModel):
    amount: Optional[str] = None
    pay_channel: Optional[str] = None
    trade_count: Optional[str] = None
