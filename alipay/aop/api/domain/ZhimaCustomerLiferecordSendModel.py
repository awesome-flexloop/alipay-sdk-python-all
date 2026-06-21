#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PushDTO import PushDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerLiferecordSendModel(AlipayModel):
    biz_date: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    data: Optional[List[PushDTO]] = None
    merchant_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    push_record_out_biz_no: Optional[str] = None
    scene: Optional[str] = None
    user_id: Optional[str] = None
