#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApprovalFlowInfo import ApprovalFlowInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntlescenterProcessDTO(AlipayModel):
    process_extra: Optional[str] = None
    process_id: Optional[str] = None
    process_info_list: Optional[List[ApprovalFlowInfo]] = None
    process_type: Optional[str] = None
