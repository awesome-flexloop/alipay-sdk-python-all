#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountBillQueryModel(AlipayModel):
    account_scene_code: Optional[str] = None
    alipay_user_id: Optional[str] = None
    bill_begin_time: Optional[str] = None
    bill_end_time: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_user_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
