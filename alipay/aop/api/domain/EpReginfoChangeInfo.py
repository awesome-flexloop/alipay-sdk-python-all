#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpReginfoChangeInfo(AlipayModel):
    after_change: Optional[str] = None
    before_change: Optional[str] = None
    change_date: Optional[str] = None
    change_matter: Optional[str] = None
    change_matter_details: Optional[str] = None
