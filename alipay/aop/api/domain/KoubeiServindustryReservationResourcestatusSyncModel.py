#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IsvCyclePropertyTimeModel import IsvCyclePropertyTimeModel
from alipay.aop.api.domain.ReservationTimeUnit import ReservationTimeUnit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiServindustryReservationResourcestatusSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    cycle_property_time: Optional[IsvCyclePropertyTimeModel] = None
    date: Optional[str] = None
    end_time: Optional[ReservationTimeUnit] = None
    industry: Optional[str] = None
    out_biz_id: Optional[str] = None
    resource_id: Optional[str] = None
    shop_id: Optional[str] = None
    start_time: Optional[ReservationTimeUnit] = None
