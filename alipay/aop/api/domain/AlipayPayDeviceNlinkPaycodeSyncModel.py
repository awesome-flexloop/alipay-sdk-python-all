#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayDeviceNlinkPaycodeSyncModel(AlipayModel):
    biz_user_id: Optional[str] = None
    create_time: Optional[str] = None
    expire_time: Optional[str] = None
    ntoken: Optional[str] = None
    paycode: Optional[str] = None
    paycode_status: Optional[str] = None
    trade_no: Optional[str] = None
