#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniEntityBindInfo import MiniEntityBindInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniShopRelationBindModel(AlipayModel):
    entity_info: Optional[List[MiniEntityBindInfo]] = None
    operation: Optional[str] = None
