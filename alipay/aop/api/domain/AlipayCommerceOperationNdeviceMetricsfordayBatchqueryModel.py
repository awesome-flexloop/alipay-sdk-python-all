#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationNdeviceMetricsfordayBatchqueryModel(AlipayModel):
    metrics_date: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    sn_list: Optional[str] = None
    store_id: Optional[str] = None
