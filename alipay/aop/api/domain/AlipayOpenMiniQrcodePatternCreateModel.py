#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniQrcodePatternCreateModel(AlipayModel):
    invoke_type: Optional[str] = None
    pattern_url: Optional[str] = None
    template_id: Optional[str] = None
