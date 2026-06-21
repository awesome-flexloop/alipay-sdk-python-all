#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EquityInfo import EquityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingDataEquitySyncModel(AlipayModel):
    biz_time: Optional[str] = None
    equity_code: Optional[str] = None
    equity_from: Optional[str] = None
    equity_id: Optional[str] = None
    equity_info: Optional[EquityInfo] = None
    open_id: Optional[str] = None
    original_biz_no: Optional[str] = None
    original_biz_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
