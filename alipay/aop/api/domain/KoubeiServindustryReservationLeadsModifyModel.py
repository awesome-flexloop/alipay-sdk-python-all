#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiServindustryReservationLeadsModifyModel(AlipayModel):
    gmt_arrived: Optional[str] = None
    gmt_reserve: Optional[str] = None
    memo: Optional[str] = None
    reservation_record_id: Optional[str] = None
    status_mark: Optional[str] = None
