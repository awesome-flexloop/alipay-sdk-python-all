#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BillRepayRequest import BillRepayRequest
from alipay.aop.api.domain.UserVo import UserVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradeBillRepayCreateModel(AlipayModel):
    bill_no: Optional[str] = None
    bill_repay_request: Optional[BillRepayRequest] = None
    out_request_no: Optional[str] = None
    pay_card_no: Optional[str] = None
    product_code: Optional[str] = None
    user: Optional[UserVo] = None
