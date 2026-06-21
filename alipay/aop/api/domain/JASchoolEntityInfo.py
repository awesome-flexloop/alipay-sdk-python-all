#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JASchoolEntityInfo(AlipayModel):
    entity_id: Optional[str] = None
    in_school_alert: Optional[str] = None
    out_school_alert: Optional[str] = None
    sign_withhold: Optional[str] = None
