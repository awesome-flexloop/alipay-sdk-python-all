#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OfflinepayErrorIndicator(AlipayModel):
    action_button: Optional[str] = None
    action_url: Optional[str] = None
    alipay_inside_tips: Optional[str] = None
    clean_card: Optional[str] = None
    default_button: Optional[str] = None
    default_url: Optional[str] = None
    desc: Optional[str] = None
    error_code: Optional[str] = None
    tips: Optional[str] = None
    type: Optional[str] = None
