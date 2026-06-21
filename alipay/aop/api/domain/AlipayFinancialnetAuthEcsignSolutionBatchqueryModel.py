#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignSolutionBatchqueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    solution_code: Optional[str] = None
    solution_name: Optional[str] = None
