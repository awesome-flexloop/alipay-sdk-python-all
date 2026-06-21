#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ZmEpAePrepayExtParam import ZmEpAePrepayExtParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAeprepayOrderPrepayModel(AlipayModel):
    ext_param: Optional[ZmEpAePrepayExtParam] = None
    make_loan_success: Optional[str] = None
    order_num: Optional[str] = None
    order_time_millis: Optional[str] = None
    seller_login_id: Optional[str] = None
    sub_order_amt: Optional[str] = None
    sub_order_ccy: Optional[str] = None
    sub_order_loan_amt: Optional[str] = None
    sub_order_loan_ccy: Optional[str] = None
    sub_order_num: Optional[str] = None
