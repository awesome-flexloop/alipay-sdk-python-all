#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RelationNodeInfo(AlipayModel):
    equity_penetration_ratio: Optional[str] = None
    layer: Optional[str] = None
    node_name: Optional[str] = None
    node_no: Optional[str] = None
    node_type: Optional[str] = None
    relation_code: Optional[str] = None
    ultimate_ratio: Optional[str] = None
