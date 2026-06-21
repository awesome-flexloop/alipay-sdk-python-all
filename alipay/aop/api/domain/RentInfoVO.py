#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FastAuditTaskInfoVO import FastAuditTaskInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentInfoVO(AlipayModel):
    fast_audit_task_info_list: Optional[List[FastAuditTaskInfoVO]] = None
    fast_audit_url: Optional[str] = None
    secure_key: Optional[str] = None
