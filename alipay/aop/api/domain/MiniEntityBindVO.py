#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MiniContentProperty import MiniContentProperty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniEntityBindVO(AlipayModel):
    entity_id: Optional[str] = None
    principal_id: Optional[str] = None
    property_list: Optional[List[MiniContentProperty]] = None
