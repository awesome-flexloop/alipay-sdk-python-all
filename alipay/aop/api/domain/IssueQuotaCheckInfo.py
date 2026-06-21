#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IssueQuotaCheckInfo(AlipayModel):
    issue_quota: Optional[str] = None
    message: Optional[str] = None
    owner_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_type: Optional[str] = None
    result: Optional[str] = None
    user_name: Optional[str] = None
