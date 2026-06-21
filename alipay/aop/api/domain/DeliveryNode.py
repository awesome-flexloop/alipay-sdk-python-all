#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryNode(AlipayModel):
    node_desc: Optional[str] = None
    node_name: Optional[str] = None
    time: Optional[str] = None
