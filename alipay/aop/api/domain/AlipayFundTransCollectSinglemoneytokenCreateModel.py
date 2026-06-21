#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransCollectSinglemoneytokenCreateModel(AlipayModel):
    biz_context: Optional[str] = None
    collect_mode: Optional[str] = None
    expire_date: Optional[str] = None
    ext_info: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_channel: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_memo: Optional[str] = None
    pay_mode: Optional[str] = None
    payee_user_id: Optional[str] = None
