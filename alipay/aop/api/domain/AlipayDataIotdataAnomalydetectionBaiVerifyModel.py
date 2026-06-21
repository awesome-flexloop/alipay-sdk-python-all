#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataIotdataAnomalydetectionBaiVerifyModel(AlipayModel):
    current_frame: Optional[str] = None
    current_time: Optional[str] = None
    previous_frame: Optional[str] = None
    previous_time: Optional[str] = None
    session_id: Optional[str] = None
