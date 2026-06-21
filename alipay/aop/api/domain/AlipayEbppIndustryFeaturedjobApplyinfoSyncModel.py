#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryFeaturedjobApplyinfoSyncModel(AlipayModel):
    apply_change_time: Optional[str] = None
    apply_id: Optional[str] = None
    apply_status: Optional[str] = None
    apply_time: Optional[str] = None
    job_id: Optional[str] = None
