#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowSubaccountDeleteModel(AlipayModel):
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    mybank_scene_code: Optional[str] = None
    mybank_scene_type: Optional[str] = None
    mybank_sub_scene: Optional[str] = None
    out_trade_no: Optional[str] = None
    out_user_id: Optional[str] = None
    partner_id: Optional[str] = None
    sub_bank_card_no: Optional[str] = None
