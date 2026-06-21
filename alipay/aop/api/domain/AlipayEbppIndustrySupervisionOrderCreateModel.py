#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionOrderCreateModel(AlipayModel):
    alipay_uid: Optional[str] = None
    amount: Optional[str] = None
    authorization_list: Optional[str] = None
    biz_scene: Optional[str] = None
    currency: Optional[str] = None
    open_id: Optional[str] = None
    order_detail_url: Optional[str] = None
    order_title: Optional[str] = None
    out_contract_no: Optional[str] = None
    out_contract_type: Optional[str] = None
    out_order_no: Optional[str] = None
