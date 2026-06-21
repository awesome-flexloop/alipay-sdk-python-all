#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrincipalFinanceDetail(AlipayModel):
    alipay_account: Optional[str] = None
    biz_date: Optional[str] = None
    cash_amount_format: Optional[str] = None
    credit_amount_format: Optional[str] = None
    cut_amount_format: Optional[str] = None
    principal_name: Optional[str] = None
    rebate_red_packet_amount_format: Optional[str] = None
    red_packet_amount_format: Optional[str] = None
    scene_type_name: Optional[str] = None
    sell_mode_name: Optional[str] = None
