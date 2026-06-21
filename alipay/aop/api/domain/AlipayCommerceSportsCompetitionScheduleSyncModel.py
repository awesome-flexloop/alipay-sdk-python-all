#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsCompetitionScheduleSyncModel(AlipayModel):
    actual_end_date: Optional[str] = None
    actual_start_date: Optional[str] = None
    cn_name: Optional[str] = None
    competition_code: Optional[str] = None
    data_version: Optional[str] = None
    discipline: Optional[str] = None
    en_name: Optional[str] = None
    end_date: Optional[str] = None
    event_unit_type: Optional[str] = None
    hot_label: Optional[str] = None
    hot_level: Optional[str] = None
    location_code: Optional[str] = None
    location_name: Optional[str] = None
    medal_flag: Optional[str] = None
    schedule_status: Optional[str] = None
    start_date: Optional[str] = None
    unit_code: Optional[str] = None
    venue_code: Optional[str] = None
    venue_name: Optional[str] = None
