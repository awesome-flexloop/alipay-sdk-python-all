#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiSecurityRiskEventSendModel(AlipayModel):
    business_info: Optional[str] = None
    gmt_occur: Optional[str] = None
    product: Optional[str] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None
