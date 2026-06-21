#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundCouponWufuLiveAcceptModel(AlipayModel):
    card_type: Optional[str] = None
    front_biz_no: Optional[str] = None
    scene: Optional[str] = None
    taobao_id: Optional[str] = None
