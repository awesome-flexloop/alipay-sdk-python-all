#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncAntbudgetGroupbudgetBatchqueryModel(AlipayModel):
    budget_fy: Optional[str] = None
    department_code: Optional[str] = None
    group_budget_code: Optional[str] = None
    operator_work_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
