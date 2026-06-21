#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ComplaintTradeInfo import ComplaintTradeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ComplaintInfoQueryResponse(AlipayModel):
    complain_amount: Optional[str] = None
    complain_content: Optional[str] = None
    complaint_trade_info_list: Optional[List[ComplaintTradeInfo]] = None
    contact: Optional[str] = None
    gmt_complain: Optional[str] = None
    gmt_overdue: Optional[str] = None
    gmt_process: Optional[str] = None
    gmt_risk_finish_time: Optional[str] = None
    id: Optional[str] = None
    opposite_name: Optional[str] = None
    opposite_pid: Optional[str] = None
    process_code: Optional[str] = None
    process_img_url_list: Optional[str] = None
    process_message: Optional[str] = None
    process_remark: Optional[str] = None
    status: Optional[str] = None
    status_description: Optional[str] = None
    task_id: Optional[str] = None
    trade_no: Optional[str] = None
