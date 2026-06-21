#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApSummaryBillViewQueryOrder import ApSummaryBillViewQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodSumapsummarybillQueryModel(AlipayModel):
    ap_summary_bill_view_query_orde: Optional[ApSummaryBillViewQueryOrder] = None
