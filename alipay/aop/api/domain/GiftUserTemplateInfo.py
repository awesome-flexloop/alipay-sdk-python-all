#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftUserTemplateInfo(AlipayModel):
    template_down_url: Optional[str] = None
    template_thumb_nail: Optional[str] = None
    template_up_url: Optional[str] = None
    valid: Optional[str] = None
    valid_end_time: Optional[str] = None
    valid_start_time: Optional[str] = None
