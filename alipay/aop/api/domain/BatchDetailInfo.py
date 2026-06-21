#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchDetailInfo(AlipayModel):
    batch_no: Optional[str] = None
    detail_no: Optional[str] = None
    ext_param: Optional[str] = None
    fail_message: Optional[str] = None
    last_modified: Optional[str] = None
    message: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_success_date: Optional[str] = None
    status: Optional[str] = None
    transfer_no: Optional[str] = None
    user_id: Optional[str] = None
