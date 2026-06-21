#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstAllocationQuotaVO(AlipayModel):
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    active: Optional[str] = None
    effective_time: Optional[str] = None
    expire_time: Optional[str] = None
    memo: Optional[str] = None
    quota_mode: Optional[str] = None
    quota_value: Optional[str] = None
