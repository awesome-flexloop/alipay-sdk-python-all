#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMerchantcardExpireperiodModifyModel(AlipayModel):
    appoint_date: Optional[str] = None
    card_id: Optional[str] = None
    expand_reason: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    period: Optional[str] = None
    period_type: Optional[str] = None
    period_value: Optional[str] = None
    update_action: Optional[str] = None
    update_type: Optional[str] = None
    user_id: Optional[str] = None
