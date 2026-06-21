#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPaymentQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    chnl_order_sn: Optional[str] = None
    med_org_ord: Optional[str] = None
    open_id: Optional[str] = None
    org_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    trade_no: Optional[str] = None
