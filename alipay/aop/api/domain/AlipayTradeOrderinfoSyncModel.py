#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeOrderinfoSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    order_biz_info: Optional[str] = None
    orig_request_no: Optional[str] = None
    out_request_no: Optional[str] = None
    trade_no: Optional[str] = None
