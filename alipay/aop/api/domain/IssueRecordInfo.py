#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IssueRecordInfo(AlipayModel):
    currency: Optional[str] = None
    issue_quota: Optional[str] = None
    issue_status: Optional[str] = None
    owner_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_type: Optional[str] = None
    quota_id: Optional[str] = None
    user_name: Optional[str] = None
