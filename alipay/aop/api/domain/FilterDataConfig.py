#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FilterChildDataConfig import FilterChildDataConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FilterDataConfig(AlipayModel):
    options: Optional[List[FilterChildDataConfig]] = None
