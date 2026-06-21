#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOrganizationNodeInfo(AlipayModel):
    name: Optional[str] = None
    node_id: Optional[str] = None
    parent_node_id: Optional[str] = None
    sort: Optional[str] = None
