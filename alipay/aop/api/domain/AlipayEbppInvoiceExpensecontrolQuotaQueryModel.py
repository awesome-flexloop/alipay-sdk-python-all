#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceExpensecontrolQuotaQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    owner_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    quota_id_list: Optional[str] = None
    quota_type: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
