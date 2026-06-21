#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SummaryBillViewQueryOrder(AlipayModel):
    arrangement_no: Optional[str] = None
    bill_end_month: Optional[str] = None
    bill_nos: Optional[str] = None
    bill_start_month: Optional[str] = None
    bill_status_list: Optional[str] = None
    biz_pd_code_list: Optional[str] = None
    fund_settle_time: Optional[str] = None
    inst_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    payer_ip_role_id: Optional[str] = None
    settle_ip_role_id_list: Optional[str] = None
    settle_status_list: Optional[str] = None
    settle_time_type_list: Optional[str] = None
    source: Optional[str] = None
    summary_dmsn_1: Optional[str] = None
