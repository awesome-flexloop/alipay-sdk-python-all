#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialOpengreenEnergyQueryModel(AlipayModel):
    biz_no: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    green_actions: Optional[str] = None
    open_id: Optional[str] = None
    pid: Optional[str] = None
    source: Optional[str] = None
    start_time: Optional[str] = None
    user_id: Optional[str] = None
