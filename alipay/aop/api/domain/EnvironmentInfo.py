#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Environmental import Environmental
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnvironmentInfo(AlipayModel):
    environmental_list: Optional[List[Environmental]] = None
    failure_code: Optional[str] = None
    failure_reason: Optional[str] = None
    goods_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    trade_no: Optional[str] = None
