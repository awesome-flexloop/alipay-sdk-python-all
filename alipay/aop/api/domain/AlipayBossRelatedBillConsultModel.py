#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossRelatedBillConsultModel(AlipayModel):
    biz_date: Optional[str] = None
    extra_infos: Optional[str] = None
    is_whole_month_valid: Optional[str] = None
    opposite_fund_type: Optional[str] = None
    opposite_fund_value: Optional[str] = None
    opposite_settle_type: Optional[str] = None
    opposite_settle_value: Optional[str] = None
    self_type: Optional[str] = None
    self_value: Optional[str] = None
