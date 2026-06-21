#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialOpengreenEnergyCreateModel(AlipayModel):
    action_time: Optional[str] = None
    biz_no: Optional[str] = None
    ext_info: Optional[str] = None
    green_actions: Optional[str] = None
    pid: Optional[str] = None
    request_scene_code: Optional[str] = None
    request_type: Optional[str] = None
    source: Optional[str] = None
