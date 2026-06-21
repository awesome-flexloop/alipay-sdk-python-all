#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDeviceinstanceOfflineModel(AlipayModel):
    biz_token: Optional[str] = None
    device_instance_id: Optional[str] = None
