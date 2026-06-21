#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubVenueAuditStatus(AlipayModel):
    out_sub_venue_id: Optional[str] = None
    sub_venue_id: Optional[str] = None
    sub_venue_status: Optional[str] = None
