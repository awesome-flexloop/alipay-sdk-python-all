#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNdeviceWorkUnbindModel(AlipayModel):
    device_sn: Optional[str] = None
    device_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    related_device_sn: Optional[str] = None
    user_id: Optional[str] = None
