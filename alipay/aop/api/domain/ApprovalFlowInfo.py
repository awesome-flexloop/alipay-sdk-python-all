#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreateESignTaskFileVO import CreateESignTaskFileVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApprovalFlowInfo(AlipayModel):
    approve_status: Optional[str] = None
    approve_time: Optional[str] = None
    approver: Optional[str] = None
    approver_name: Optional[str] = None
    approver_nick_name: Optional[str] = None
    attachement_list: Optional[List[CreateESignTaskFileVO]] = None
    comments: Optional[str] = None
    index: Optional[str] = None
    node: Optional[str] = None
