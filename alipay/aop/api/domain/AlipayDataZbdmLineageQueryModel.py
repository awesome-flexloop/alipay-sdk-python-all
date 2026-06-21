#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataZbdmLineageQueryModel(AlipayModel):
    direction: Optional[str] = None
    edge_type: Optional[str] = None
    max_depth: Optional[str] = None
    start_ids: Optional[str] = None
