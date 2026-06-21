#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DataDim(AlipayModel):
    dim_name: Optional[str] = None
    dim_type: Optional[str] = None
    dim_value: Optional[str] = None
