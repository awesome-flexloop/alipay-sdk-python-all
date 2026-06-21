#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskComplaintInfoBatchqueryModel(AlipayModel):
    current_page_num: Optional[str] = None
    gmt_complaint_end: Optional[str] = None
    gmt_complaint_start: Optional[str] = None
    gmt_process_end: Optional[str] = None
    gmt_process_start: Optional[str] = None
    page_size: Optional[str] = None
    status_list: Optional[str] = None
    task_id: Optional[str] = None
    task_id_list: Optional[str] = None
    trade_no: Optional[str] = None
    upgrade: Optional[str] = None
