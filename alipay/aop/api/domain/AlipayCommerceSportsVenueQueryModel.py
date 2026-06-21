#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsVenueQueryModel(AlipayModel):
    out_venue_id: Optional[str] = None
    venue_id: Optional[str] = None
