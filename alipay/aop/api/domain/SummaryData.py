#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SummaryData(AlipayModel):
    adult: Optional[str] = None
    avg_stop_time: Optional[str] = None
    back_interception_rate: Optional[str] = None
    elder: Optional[str] = None
    end_time: Optional[str] = None
    face_interception_rate: Optional[str] = None
    female: Optional[str] = None
    male: Optional[str] = None
    nonage: Optional[str] = None
    person_view: Optional[str] = None
    side_interception_rate: Optional[str] = None
    start_time: Optional[str] = None
