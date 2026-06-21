#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentFastAuditTaskInfoVO import RentFastAuditTaskInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentFastAuditInfoVO(AlipayModel):
    fast_audit_task_info_list: Optional[List[RentFastAuditTaskInfoVO]] = None
    fast_audit_url: Optional[str] = None
    secure_key: Optional[str] = None
