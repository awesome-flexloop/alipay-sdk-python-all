#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubFee import SubFee
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargeInfo(AlipayModel):
    charge_fee: Optional[str] = None
    charge_type: Optional[str] = None
    is_rating_on_switch: Optional[str] = None
    is_rating_on_trade_receiver: Optional[str] = None
    original_charge_fee: Optional[str] = None
    sub_fee_detail_list: Optional[List[SubFee]] = None
    switch_fee_rate: Optional[str] = None
