#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniContentPropertyInfo import MiniContentPropertyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniEntityBindInfo(AlipayModel):
    entity_id: Optional[str] = None
    property_list: Optional[List[MiniContentPropertyInfo]] = None
