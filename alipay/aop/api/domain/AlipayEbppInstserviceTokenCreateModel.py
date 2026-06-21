#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceTokenCreateModel(AlipayModel):
    agent_channel: Optional[str] = None
    agent_code: Optional[str] = None
    bill_key: Optional[str] = None
    bill_type: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_type: Optional[str] = None
    deduct_amount: Optional[str] = None
    ededuct_product_code: Optional[str] = None
    execute_date: Optional[str] = None
    inst_id: Optional[str] = None
    out_agreement_id: Optional[str] = None
    pay_mode: Optional[str] = None
    service_desc: Optional[str] = None
    sub_biz_type: Optional[str] = None
    threshold_amount: Optional[str] = None
    title: Optional[str] = None
