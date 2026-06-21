#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NodeOperateDTO import NodeOperateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApproveNodePageGroupDTO(AlipayModel):
    ant_process_group_puid: Optional[str] = None
    approve_node_group_list: Optional[List[NodeOperateDTO]] = None
