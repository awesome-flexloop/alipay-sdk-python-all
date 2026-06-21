#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsInfoDTO import GoodsInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserTradeInfoDTO(AlipayModel):
    goods_info_list: Optional[List[GoodsInfoDTO]] = None
    partner_id: Optional[str] = None
    risk_level: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_time: Optional[str] = None
    unfiltered_total_goods_count: Optional[str] = None
    user_id: Optional[str] = None
