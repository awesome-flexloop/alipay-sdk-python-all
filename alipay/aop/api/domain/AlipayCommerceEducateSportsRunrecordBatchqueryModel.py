#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSportsRunrecordBatchqueryModel(AlipayModel):
    employee_no: Optional[str] = None
    end_date: Optional[str] = None
    organization_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    start_date: Optional[str] = None
