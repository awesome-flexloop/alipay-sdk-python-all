#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TreeNodeInfo(AlipayModel):
    biz_info: Optional[str] = None
    merchant_node_id: Optional[str] = None
    merchant_node_name: Optional[str] = None
    node_biz_type: Optional[str] = None
