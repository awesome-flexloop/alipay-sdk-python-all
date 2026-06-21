#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleQcReportResult import RecycleQcReportResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQcReportCheckItem(AlipayModel):
    is_consistent: Optional[str] = None
    merchant_check_result: Optional[RecycleQcReportResult] = None
    user_self_check_result: Optional[RecycleQcReportResult] = None
