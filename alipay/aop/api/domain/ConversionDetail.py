#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConversionDetail(AlipayModel):
    conversion_id: Optional[str] = None
    conversion_name: Optional[str] = None
    conversion_type: Optional[str] = None
    conversion_type_name: Optional[str] = None
    status: Optional[str] = None
