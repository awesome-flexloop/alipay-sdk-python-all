#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossRelatedCompanyConsultModel(AlipayModel):
    biz_time_in_mills: Optional[str] = None
    is_whole_month_valid: Optional[str] = None
    type: Optional[str] = None
    value: Optional[str] = None
