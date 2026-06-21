#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountInstfundAllocationBatchqueryModel(AlipayModel):
    max_gmt_execute_time: Optional[str] = None
    min_gmt_execute_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
