#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CumulateDataDetail(AlipayModel):
    action_type: Optional[str] = None
    biz_time: Optional[str] = None
    data_type: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_desc: Optional[str] = None
    out_biz_no: Optional[str] = None
    refer_out_biz_no: Optional[str] = None
    sub_data_type: Optional[str] = None
    task_amount: Optional[str] = None
    task_desc: Optional[str] = None
    task_times: Optional[str] = None
