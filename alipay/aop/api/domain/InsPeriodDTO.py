#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsPeriodDTO(AlipayModel):
    option_tag: Optional[str] = None
    period: Optional[str] = None
    recommend: Optional[str] = None
    unit: Optional[str] = None
