#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppApiUsedOverviewDTO(AlipayModel):
    info_name: Optional[str] = None
    info_type: Optional[str] = None
