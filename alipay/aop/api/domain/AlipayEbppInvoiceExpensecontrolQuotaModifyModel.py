#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolQuotaModifyModel(AlipayModel):
    account_id: Optional[str] = None
    action: Optional[str] = None
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    enterprise_id: Optional[str] = None
    outer_source_id: Optional[str] = None
    platform: Optional[str] = None
    quota_id: Optional[str] = None
    share_mode: Optional[str] = None
