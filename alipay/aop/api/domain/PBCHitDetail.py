#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PBCHitDetail(AlipayModel):
    match_param: Optional[str] = None
    query_param: Optional[str] = None
    record_aka: Optional[str] = None
    record_birth: Optional[str] = None
    record_gender: Optional[str] = None
    record_id: Optional[str] = None
    record_name: Optional[str] = None
    record_nation: Optional[str] = None
    record_type: Optional[str] = None
    reference_id: Optional[str] = None
    scan_event_id: Optional[str] = None
