#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CrowdOperationNodeOptionGroup import CrowdOperationNodeOptionGroup
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdOperationNode(AlipayModel):
    node_code: Optional[str] = None
    node_desc: Optional[str] = None
    node_name: Optional[str] = None
    node_option_group: Optional[CrowdOperationNodeOptionGroup] = None
    node_option_group_id: Optional[str] = None
    node_show_type: Optional[str] = None
    node_type: Optional[str] = None
    parent_node_code: Optional[str] = None
