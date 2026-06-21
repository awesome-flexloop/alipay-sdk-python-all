#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpIsvBillSyncModel(AlipayModel):
    end_time: Optional[str] = None
    generate_time: Optional[str] = None
    item_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_time: Optional[str] = None
    price: Optional[str] = None
    promotor_pid: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    sub_promotor_pid: Optional[str] = None
