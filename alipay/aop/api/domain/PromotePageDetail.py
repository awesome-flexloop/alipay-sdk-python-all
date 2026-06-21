#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromotePageProperty import PromotePageProperty
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotePageDetail(AlipayModel):
    gmt_create: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    property_list: Optional[List[PromotePageProperty]] = None
    type: Optional[str] = None
