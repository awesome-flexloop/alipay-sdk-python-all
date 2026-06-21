#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundItem(AlipayModel):
    amount: Optional[str] = None
    fund_create_time: Optional[str] = None
    fund_finish_time: Optional[str] = None
    fund_in_out: Optional[str] = None
    fund_modify_time: Optional[str] = None
    fund_tool_type_name: Optional[str] = None
    gmt_biz_create: Optional[str] = None
    owner_card_no: Optional[str] = None
    promo_fund_tool: Optional[str] = None
