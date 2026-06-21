#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileDTO import FileDTO
from alipay.aop.api.domain.PersonDTO import PersonDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WorkflowLogDTO(AlipayModel):
    approval_role: Optional[str] = None
    approve_time: Optional[str] = None
    approver: Optional[PersonDTO] = None
    attachments: Optional[List[FileDTO]] = None
    comments: Optional[str] = None
    operation: Optional[str] = None
