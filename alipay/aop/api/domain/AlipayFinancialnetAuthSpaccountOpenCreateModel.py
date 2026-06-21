#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthSpaccountOpenCreateModel(AlipayModel):
    bank_card_inst: Optional[str] = None
    bank_card_no: Optional[str] = None
    bank_card_type: Optional[str] = None
    biz_identity: Optional[str] = None
    inst_id: Optional[str] = None
    openid: Optional[str] = None
    sign_product_id: Optional[str] = None
    user_id: Optional[str] = None
