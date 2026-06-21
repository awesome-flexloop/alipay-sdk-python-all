#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdOperationNodeOptionDetail(AlipayModel):
    desc: Optional[str] = None
    id: Optional[str] = None
    parent_id: Optional[str] = None
    parent_value: Optional[str] = None
    priority: Optional[str] = None
    text: Optional[str] = None
    value: Optional[str] = None
