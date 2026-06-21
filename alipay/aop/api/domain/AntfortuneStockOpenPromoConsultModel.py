#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockOpenPromoConsultModel(AlipayModel):
    amount: Optional[str] = None
    check_available_camp: Optional[str] = None
    fix_price_send: Optional[str] = None
    front_ctl_rec_context: Optional[str] = None
    interest_id: Optional[str] = None
    open_id: Optional[str] = None
    prize_id: Optional[str] = None
    user_id: Optional[str] = None
