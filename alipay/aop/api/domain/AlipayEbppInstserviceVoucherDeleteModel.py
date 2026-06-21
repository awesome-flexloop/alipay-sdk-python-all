#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceVoucherDeleteModel(AlipayModel):
    biz_date: Optional[str] = None
    biz_no: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    voucher_id: Optional[str] = None
