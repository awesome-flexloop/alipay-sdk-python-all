#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneCouponSendModel(AlipayModel):
    channel_user_id: Optional[str] = None
    channel_user_source: Optional[str] = None
    dimension_id: Optional[str] = None
    dimension_type: Optional[str] = None
    market_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    service_scenario: Optional[str] = None
