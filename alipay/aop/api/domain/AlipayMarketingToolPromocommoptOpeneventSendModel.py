#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolPromocommoptOpeneventSendModel(AlipayModel):
    biz_time: Optional[str] = None
    event_code: Optional[str] = None
    ext_info: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
