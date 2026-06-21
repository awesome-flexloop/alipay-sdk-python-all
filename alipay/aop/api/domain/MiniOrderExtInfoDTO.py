#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttrExtInfoDTO import AttrExtInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniOrderExtInfoDTO(AlipayModel):
    addition_rebate_base_price: Optional[str] = None
    alipay_account: Optional[str] = None
    attr_ext_info_list: Optional[List[AttrExtInfoDTO]] = None
    credit_code: Optional[str] = None
    deduct_sign_scene: Optional[str] = None
    deposit_payment: Optional[str] = None
    door_time: Optional[str] = None
    order_str: Optional[str] = None
    order_trade_type: Optional[str] = None
    out_order_risk_info: Optional[str] = None
    submit_order_callback_ext_str: Optional[str] = None
    trade_no: Optional[str] = None
