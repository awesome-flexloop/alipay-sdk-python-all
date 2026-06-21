#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Participant import Participant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransAppConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_info: Optional[Participant] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
    trans_amount: Optional[str] = None
