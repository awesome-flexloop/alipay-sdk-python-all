#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiUserServeInfo(AlipayModel):
    ability_grade: Optional[str] = None
    service_capacity: Optional[str] = None
