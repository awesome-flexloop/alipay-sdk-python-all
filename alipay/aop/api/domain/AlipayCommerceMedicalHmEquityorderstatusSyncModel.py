#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HmAppointInfo import HmAppointInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHmEquityorderstatusSyncModel(AlipayModel):
    appoint_info_list: Optional[List[HmAppointInfo]] = None
    hm_uid: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
