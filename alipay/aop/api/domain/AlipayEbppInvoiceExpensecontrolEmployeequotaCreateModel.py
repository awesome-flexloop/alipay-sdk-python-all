#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolEmployeequotaCreateModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    effective_end_date: Optional[str] = None
    effective_start_date: Optional[str] = None
    outer_source_id: Optional[str] = None
    owner_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_type: Optional[str] = None
    platform: Optional[str] = None
    quota_model: Optional[str] = None
    quota_value: Optional[str] = None
