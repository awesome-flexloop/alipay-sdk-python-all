#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryMiniAppContentInfo(AlipayModel):
    mini_app_delivery_type: Optional[str] = None
    mini_app_id: Optional[str] = None
    service_code_list: Optional[str] = None
