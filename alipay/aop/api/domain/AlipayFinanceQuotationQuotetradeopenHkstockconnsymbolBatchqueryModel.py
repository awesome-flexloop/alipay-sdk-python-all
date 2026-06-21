#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PageCond import PageCond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinanceQuotationQuotetradeopenHkstockconnsymbolBatchqueryModel(AlipayModel):
    conn_types: Optional[str] = None
    page_cond: Optional[PageCond] = None
    symbols: Optional[str] = None
