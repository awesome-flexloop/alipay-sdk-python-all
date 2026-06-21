#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfarmProjectTargetInfo(AlipayModel):
    current_donation_count: Optional[str] = None
    donation_target_id: Optional[str] = None
    donation_target_name: Optional[str] = None
    quota: Optional[str] = None
