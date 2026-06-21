#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecycleQcReportCheckItems import RecycleQcReportCheckItems
from alipay.aop.api.domain.RecycleQcReportProductInfo import RecycleQcReportProductInfo
from alipay.aop.api.domain.RecycleQcReportSummaryInfo import RecycleQcReportSummaryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleQcreportUploadModel(AlipayModel):
    check_items: Optional[List[RecycleQcReportCheckItems]] = None
    merchant_no: Optional[str] = None
    merchant_report_url: Optional[str] = None
    openid: Optional[str] = None
    out_order_id: Optional[str] = None
    product_info: Optional[RecycleQcReportProductInfo] = None
    report_confirm: Optional[str] = None
    summary: Optional[RecycleQcReportSummaryInfo] = None
    user_id: Optional[str] = None
