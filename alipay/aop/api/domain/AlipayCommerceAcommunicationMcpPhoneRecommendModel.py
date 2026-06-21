#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationMcpPhoneRecommendModel(AlipayModel):
    faces: Optional[str] = None
    mobile: Optional[str] = None
    scene: Optional[str] = None
    sub_source: Optional[str] = None
