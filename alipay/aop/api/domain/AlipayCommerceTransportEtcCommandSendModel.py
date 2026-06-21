#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcCommandSendModel(AlipayModel):
    biz_time: Optional[str] = None
    command_reason: Optional[str] = None
    corp_id: Optional[str] = None
    etc_switch_status: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
