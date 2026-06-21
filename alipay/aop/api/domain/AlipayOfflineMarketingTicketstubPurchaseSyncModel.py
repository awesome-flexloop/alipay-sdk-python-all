#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketingTicketstubPurchaseSyncModel(AlipayModel):
    action_type: Optional[str] = None
    biz_no: Optional[str] = None
    buyer_info: Optional[str] = None
    order_no: Optional[str] = None
    order_time: Optional[str] = None
    scene_code: Optional[str] = None
    stub_info: Optional[str] = None
    venue_code: Optional[str] = None
