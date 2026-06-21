#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConversionDataDetail(AlipayModel):
    conversion_id: Optional[str] = None
    conversion_result: Optional[str] = None
