#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JointAccountQuotaRespDTO(AlipayModel):
    custom_begin_date: Optional[str] = None
    custom_end_date: Optional[str] = None
    quota_dimension: Optional[str] = None
    quota_remain: Optional[str] = None
    quota_remain_count: Optional[str] = None
    quota_total: Optional[str] = None
    quota_used: Optional[str] = None
