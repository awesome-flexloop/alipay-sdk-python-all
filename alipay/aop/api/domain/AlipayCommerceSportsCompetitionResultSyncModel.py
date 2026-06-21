#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsCompetitionResultSyncModel(AlipayModel):
    bib: Optional[str] = None
    competition_code: Optional[str] = None
    competitor_code: Optional[str] = None
    competitor_type: Optional[str] = None
    composition_athletes: Optional[str] = None
    data_version: Optional[str] = None
    diff: Optional[str] = None
    irm: Optional[str] = None
    pty: Optional[str] = None
    qualification_mark: Optional[str] = None
    rank: Optional[str] = None
    record_indicators: Optional[str] = None
    result: Optional[str] = None
    result_status: Optional[str] = None
    result_type: Optional[str] = None
    sort_order: Optional[str] = None
    start_sort_order: Optional[str] = None
    unit_code: Optional[str] = None
    wlt: Optional[str] = None
