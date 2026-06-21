#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppPocketmoneyPromoConsultModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_value: Optional[str] = None
    device_id: Optional[str] = None
    extra_device_id: Optional[str] = None
    os_type: Optional[str] = None
    red_packet_flag: Optional[str] = None
    solution_vendor: Optional[str] = None
