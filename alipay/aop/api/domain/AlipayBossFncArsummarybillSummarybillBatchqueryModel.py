#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SummaryBillViewQueryOrder import SummaryBillViewQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncArsummarybillSummarybillBatchqueryModel(AlipayModel):
    summary_bill_view_query_order: Optional[SummaryBillViewQueryOrder] = None
