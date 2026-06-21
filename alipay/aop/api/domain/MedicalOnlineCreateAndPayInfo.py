#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalOnlineCreateAndPayInfo(AlipayModel):
    chnl_ord_sn: Optional[str] = None
    med_org_ord: Optional[str] = None
    out_trade_no: Optional[str] = None
    pay_order_id: Optional[str] = None
    pay_url: Optional[str] = None
    status: Optional[str] = None
