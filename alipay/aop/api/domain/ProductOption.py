#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductOption(AlipayModel):
    max_unit: Optional[str] = None
    min_unit: Optional[str] = None
    option_code: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
