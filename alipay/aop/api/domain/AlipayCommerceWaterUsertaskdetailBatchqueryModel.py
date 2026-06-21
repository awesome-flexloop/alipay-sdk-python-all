#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWaterUsertaskdetailBatchqueryModel(AlipayModel):
    end_date: Optional[str] = None
    out_order_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    send_shop_name: Optional[str] = None
    start_date: Optional[str] = None
    task_id: Optional[str] = None
    uid: Optional[str] = None
    uid_open_id: Optional[str] = None
    user_task_pay_status: Optional[str] = None
    user_task_status: Optional[str] = None
