#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateNodeInfoModifyModel(AlipayModel):
    inst_id: Optional[str] = None
    node_id: Optional[str] = None
    node_logo: Optional[str] = None
    node_name: Optional[str] = None
    parent_id: Optional[str] = None
