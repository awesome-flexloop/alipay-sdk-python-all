#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NSalesSubActivity import NSalesSubActivity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NSalesActivity(AlipayModel):
    activity_dvc_sn: Optional[str] = None
    activity_id: Optional[str] = None
    activity_type: Optional[str] = None
    create_time: Optional[str] = None
    end_time: Optional[str] = None
    period_list: Optional[List[NSalesSubActivity]] = None
    skip_dates: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
