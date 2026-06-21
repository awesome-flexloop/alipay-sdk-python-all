#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TicketPassager import TicketPassager
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TicketOrderDetailInfo(AlipayModel):
    good_desc: Optional[str] = None
    good_id: Optional[str] = None
    good_name: Optional[str] = None
    num: Optional[str] = None
    order_id: Optional[str] = None
    passagers: Optional[List[TicketPassager]] = None
