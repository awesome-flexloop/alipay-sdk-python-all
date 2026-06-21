#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcoApplySchedule import EcoApplySchedule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthousePublicrentApplyscheduleSyncModel(AlipayModel):
    apply_schedule_list: Optional[List[EcoApplySchedule]] = None
    cert_no: Optional[str] = None
    rent_id: Optional[str] = None
