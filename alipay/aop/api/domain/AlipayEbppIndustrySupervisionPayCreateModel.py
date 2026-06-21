#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionPayCreateModel(AlipayModel):
    alipay_uid: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    currency: Optional[str] = None
    open_id: Optional[str] = None
    out_flow_id: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_title: Optional[str] = None
    payee_participant_info: Optional[str] = None
    remark: Optional[str] = None
    tag: Optional[str] = None
    time_expire: Optional[str] = None
