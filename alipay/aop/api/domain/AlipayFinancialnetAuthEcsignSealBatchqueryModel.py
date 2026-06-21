#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignSealBatchqueryModel(AlipayModel):
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    seal_id: Optional[str] = None
    seal_name: Optional[str] = None
