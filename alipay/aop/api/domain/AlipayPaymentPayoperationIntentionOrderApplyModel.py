#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPaymentPayoperationIntentionOrderApplyModel(AlipayModel):
    biz_id: Optional[str] = None
    mobile_phone: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_by_alipay: Optional[str] = None
    pay_time: Optional[str] = None
    right_code: Optional[str] = None
    scene_code: Optional[str] = None
    send_reason: Optional[str] = None
    source_code: Optional[str] = None
