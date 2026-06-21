#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfInstmessageNotifyModel(AlipayModel):
    address: Optional[str] = None
    balance: Optional[str] = None
    bill_date: Optional[str] = None
    billkey: Optional[str] = None
    biz_no: Optional[str] = None
    biz_status: Optional[str] = None
    biz_type: Optional[str] = None
    extend_field: Optional[str] = None
    fine_amount: Optional[str] = None
    inst: Optional[str] = None
    inst_name: Optional[str] = None
    inst_time: Optional[str] = None
    open_id: Optional[str] = None
    org_code: Optional[str] = None
    owe_amount: Optional[str] = None
    owner_name: Optional[str] = None
    remark: Optional[str] = None
    scene_code: Optional[str] = None
    source: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
