#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVerificationTradeSyncModel(AlipayModel):
    action_type: Optional[str] = None
    alipay_refund_no: Optional[str] = None
    alipay_trade_no: Optional[str] = None
    biz_info: Optional[str] = None
    operation_time: Optional[str] = None
    out_trade_no: Optional[str] = None
    scene_code: Optional[str] = None
