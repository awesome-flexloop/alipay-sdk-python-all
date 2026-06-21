#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpLitigationNoticeInfo(AlipayModel):
    body: Optional[str] = None
    parties: Optional[str] = None
    proclamation_date: Optional[str] = None
    proclamation_people: Optional[str] = None
    proclamation_type: Optional[str] = None
