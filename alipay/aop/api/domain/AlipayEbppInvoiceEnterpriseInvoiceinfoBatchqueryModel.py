#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceEnterpriseInvoiceinfoBatchqueryModel(AlipayModel):
    employee_id: Optional[str] = None
    end_time: Optional[str] = None
    enterprise_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    reimburse_status_list: Optional[str] = None
    start_time: Optional[str] = None
