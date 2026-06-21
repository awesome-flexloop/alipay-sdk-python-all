#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherSendModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_dt: Optional[str] = None
    ch_info: Optional[str] = None
    merchant_order_url: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    trade_channel: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
