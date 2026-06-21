#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotDeliveryContentInfo(AlipayModel):
    activity_ids: Optional[str] = None
    display_app_id: Optional[str] = None
