#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantIndirectCollectionAnalysisChannelTradeInfo import MerchantIndirectCollectionAnalysisChannelTradeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantIndirectCollectionAnalysisTimeLineRecord(AlipayModel):
    channel_trade: Optional[List[MerchantIndirectCollectionAnalysisChannelTradeInfo]] = None
    end_time: Optional[str] = None
    refund_amount: Optional[str] = None
    settle_amount: Optional[str] = None
    start_time: Optional[str] = None
    total_amount: Optional[str] = None
    total_trade_count: Optional[str] = None
