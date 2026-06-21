#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DoctorContentStatisticalResult(AlipayModel):
    article_pv_total: Optional[str] = None
    article_total: Optional[str] = None
    live_pv_total: Optional[str] = None
    live_total: Optional[str] = None
    merchant_doctor_id: Optional[str] = None
    praise_count: Optional[str] = None
    video_pv_total: Optional[str] = None
    video_total: Optional[str] = None
