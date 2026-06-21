#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JointAccountQuotaDTO(AlipayModel):
    custom_begin_date: Optional[str] = None
    custom_end_date: Optional[str] = None
    quota_dimension: Optional[str] = None
    quota_total: Optional[str] = None
