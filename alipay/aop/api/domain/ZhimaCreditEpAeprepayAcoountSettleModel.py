#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmEpAePrepayExtParam import ZmEpAePrepayExtParam
from alipay.aop.api.domain.ZmepAePrepayWriteOffDetailDTO import ZmepAePrepayWriteOffDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpAeprepayAcoountSettleModel(AlipayModel):
    actual_amount: Optional[str] = None
    actual_amount_currency: Optional[str] = None
    apply_amount: Optional[str] = None
    apply_amount_currency: Optional[str] = None
    channel: Optional[str] = None
    ext_param: Optional[ZmEpAePrepayExtParam] = None
    seller_login_id: Optional[str] = None
    write_off_apply_no: Optional[str] = None
    write_off_order_param_list: Optional[List[ZmepAePrepayWriteOffDetailDTO]] = None
