#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceEnterpriseconsumeConsumeBatchqueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    consumption_end: Optional[str] = None
    consumption_start: Optional[str] = None
    employee_list: Optional[str] = None
    employee_open_ids: Optional[str] = None
