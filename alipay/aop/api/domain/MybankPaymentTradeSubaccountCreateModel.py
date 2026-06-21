#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankPaymentTradeSubaccountCreateModel(AlipayModel):
    account_name: Optional[str] = None
    currency_value: Optional[str] = None
    out_channel_id: Optional[str] = None
    out_channel_type: Optional[str] = None
    parent_account_name: Optional[str] = None
    parent_account_type: Optional[str] = None
    parent_card_no: Optional[str] = None
    request_no: Optional[str] = None
    scene_code: Optional[str] = None
