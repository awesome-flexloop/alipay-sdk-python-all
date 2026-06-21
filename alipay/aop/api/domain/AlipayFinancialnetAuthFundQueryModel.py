#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthFundQueryModel(AlipayModel):
    account_no: Optional[str] = None
    bank_card_no: Optional[str] = None
    biz_ext_id: Optional[str] = None
    biz_ext_info: Optional[str] = None
    biz_ext_type: Optional[str] = None
    biz_type: Optional[str] = None
    contract_id: Optional[str] = None
    inst_id: Optional[str] = None
    mobile_num: Optional[str] = None
    product_id: Optional[str] = None
    scene_id: Optional[str] = None
    submit_no: Optional[str] = None
    user_id: Optional[str] = None
