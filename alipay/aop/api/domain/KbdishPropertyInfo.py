#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishPropertyValueInfo import KbdishPropertyValueInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishPropertyInfo(AlipayModel):
    max_count_limit: Optional[str] = None
    min_count_limit: Optional[str] = None
    property_name: Optional[str] = None
    property_value_info_list: Optional[List[KbdishPropertyValueInfo]] = None
    sort: Optional[str] = None
