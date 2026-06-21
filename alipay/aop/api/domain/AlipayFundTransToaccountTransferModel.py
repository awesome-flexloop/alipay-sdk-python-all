#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransToaccountTransferModel(AlipayModel):
    amount: Optional[str] = None
    ext_param: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_account: Optional[str] = None
    payee_real_name: Optional[str] = None
    payee_type: Optional[str] = None
    payer_real_name: Optional[str] = None
    payer_show_name: Optional[str] = None
    remark: Optional[str] = None
