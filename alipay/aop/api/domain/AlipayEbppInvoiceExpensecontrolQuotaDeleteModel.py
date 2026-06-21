#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolQuotaDeleteModel(AlipayModel):
    enterprise_id: Optional[str] = None
    issue_batch_id: Optional[str] = None
    quota_id: Optional[str] = None
