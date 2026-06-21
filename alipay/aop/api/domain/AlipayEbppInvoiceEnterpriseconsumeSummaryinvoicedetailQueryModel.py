#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceEnterpriseconsumeSummaryinvoicedetailQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    summary_id: Optional[str] = None
