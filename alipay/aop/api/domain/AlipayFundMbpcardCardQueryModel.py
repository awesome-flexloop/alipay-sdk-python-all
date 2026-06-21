#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundMbpcardCardQueryModel(AlipayModel):
    alipay_identity_id: Optional[str] = None
    alipay_identity_type: Optional[str] = None
    bind_user_name: Optional[str] = None
    card_no: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
