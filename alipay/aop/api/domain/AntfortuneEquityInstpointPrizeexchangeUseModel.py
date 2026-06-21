#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneEquityInstpointPrizeexchangeUseModel(AlipayModel):
    mobile: Optional[str] = None
    out_biz_no: Optional[str] = None
    prize_no: Optional[str] = None
    user_id: Optional[str] = None
