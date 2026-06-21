#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TradeFundBillDetail import TradeFundBillDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeInfoDTO(AlipayModel):
    buyer_id: Optional[str] = None
    create_time: Optional[str] = None
    platform_order_id: Optional[str] = None
    total_amount: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_fund_bill_list: Optional[List[TradeFundBillDetail]] = None
    trade_no: Optional[str] = None
    trade_status: Optional[str] = None
