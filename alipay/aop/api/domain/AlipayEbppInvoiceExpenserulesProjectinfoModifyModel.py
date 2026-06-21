#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpenserulesProjectinfoModifyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
