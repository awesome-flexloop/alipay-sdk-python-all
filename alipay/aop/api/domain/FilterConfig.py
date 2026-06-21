#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FilterDataConfig import FilterDataConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FilterConfig(AlipayModel):
    data: Optional[FilterDataConfig] = None
    icon: Optional[str] = None
    key: Optional[str] = None
    price: Optional[str] = None
    text: Optional[str] = None
