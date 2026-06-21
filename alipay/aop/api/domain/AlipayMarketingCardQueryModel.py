#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardUserInfo import CardUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardQueryModel(AlipayModel):
    card_user_info: Optional[CardUserInfo] = None
    ext_info: Optional[str] = None
    target_card_no: Optional[str] = None
    target_card_no_type: Optional[str] = None
    template_id: Optional[str] = None
