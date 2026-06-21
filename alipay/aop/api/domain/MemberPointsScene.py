#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PointsExchangeInfo import PointsExchangeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberPointsScene(AlipayModel):
    exchange_info: Optional[PointsExchangeInfo] = None
    kb_trade_no: Optional[str] = None
    mall_id: Optional[str] = None
    modify_time: Optional[str] = None
    oper_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    points_balance: Optional[str] = None
