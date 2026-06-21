#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WatchPromoPrizeDetail(AlipayModel):
    biz_data: Optional[str] = None
    biz_no: Optional[str] = None
    jump_alipay_url: Optional[str] = None
    prize_state: Optional[str] = None
    prize_type: Optional[str] = None
    skin_id: Optional[str] = None
