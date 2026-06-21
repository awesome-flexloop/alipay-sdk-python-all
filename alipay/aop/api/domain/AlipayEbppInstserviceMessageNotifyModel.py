#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceMessageNotifyModel(AlipayModel):
    balance: Optional[str] = None
    bill_amount: Optional[str] = None
    bill_date: Optional[str] = None
    bill_inst: Optional[str] = None
    bill_inst_desc: Optional[str] = None
    bill_key: Optional[str] = None
    bill_last_date: Optional[str] = None
    bill_no: Optional[str] = None
    bill_type: Optional[str] = None
    biz_type: Optional[str] = None
    extend_data: Optional[str] = None
    notify_date: Optional[str] = None
    notify_desc: Optional[str] = None
    notify_type: Optional[str] = None
    open_id: Optional[str] = None
    sub_biz_type: Optional[str] = None
    threshold_amount: Optional[str] = None
    user_address: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
